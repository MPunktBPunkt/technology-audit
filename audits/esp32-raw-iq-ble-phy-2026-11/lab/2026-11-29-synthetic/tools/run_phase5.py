#!/usr/bin/env python3
"""A-2026-122 Phase 5 — Synthetic BLE 1M → CAP16-like → Normalizer → Fallback-D PHY."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))

from ble_packet import build_adv_ind, cross_check_scapy, save_vector, verify_crc  # noqa: E402
from gfsk_demod import decode_ble1m  # noqa: E402
from gfsk_mod import add_awgn, load_params, modulate_gfsk, resample_linear  # noqa: E402
from normalizer import complex_to_cap16_iq, normalize_cap16, write_cf32, write_meta  # noqa: E402
from validate_signal import validate_iq  # noqa: E402

RESULTS = ROOT / "results"
VECTORS = ROOT / "vectors"


def run_case(
    name: str,
    params: dict,
    *,
    snr_db: float | None = None,
    cfo_hz: float = 0.0,
    amplitude: float | None = None,
    wrong_iq_order: bool = False,
    wrong_sample_rate: bool = False,
) -> dict:
    case_dir = VECTORS / name
    case_dir.mkdir(parents=True, exist_ok=True)
    out_dir = RESULTS / name
    out_dir.mkdir(parents=True, exist_ok=True)

    vec = build_adv_ind(
        bytes.fromhex("ffeeddccbbaa"),
        bytes.fromhex("020106"),
        channel_index=int(params["channel_index"]),
    )
    save_vector(vec, case_dir)

    fs = float(params["synthetic_sample_rate_hz"])
    amp = float(params["amplitude"] if amplitude is None else amplitude)
    iq = modulate_gfsk(
        vec.air_bits,
        sample_rate=fs,
        symbol_rate=float(params["symbol_rate_hz"]),
        bt=float(params["bt"]),
        freq_dev_hz=float(params["frequency_deviation_hz"]),
        amplitude=amp,
        phase0=float(params["initial_phase_rad"]),
        cfo_hz=cfo_hz,
    )
    if snr_db is not None:
        iq = add_awgn(iq, snr_db, seed=int(params["random_seed"]) + hash(name) % 1000)

    # pad silence so AA search has room / timing margin
    pad = np.zeros(int(0.00005 * fs), dtype=np.complex64)  # 50 µs
    iq = np.concatenate([pad, iq, pad])

    sig_rep = validate_iq(
        iq,
        fs,
        float(params["symbol_rate_hz"]),
        len(vec.air_bits),
        out_dir / "signal_validate.json",
    )
    write_cf32(out_dir / "synthetic_cf32.bin", iq)

    # Map to ESP-SDR CAP16-like at 80 MS/s (explicit resample)
    fs_cap = float(params["esp_sdr_capture_rate_hz"])
    iq_80 = resample_linear(iq, fs, fs_cap)
    raw = complex_to_cap16_iq(iq_80)
    if wrong_iq_order:
        # break convention: store (I, +Q) instead of (I, -Q)
        i = raw[0::2].copy()
        neg_q = raw[1::2].copy()
        q = -neg_q
        raw = np.empty_like(raw)
        raw[0::2] = i
        raw[1::2] = q  # wrong: should be -Q
    (out_dir / "cap16_like_iq.int8").write_bytes(raw.tobytes())

    # Normalizer
    decode_rate = fs_cap
    if wrong_sample_rate:
        decode_rate = fs_cap / 2.0  # intentional mismatch

    norm = normalize_cap16(
        raw,
        sample_rate_hz=decode_rate,
        center_frequency_hz=float(params["center_frequency_baseband_hz"]),
        source_capture_id=f"synthetic-{name}",
        timestamp_host="2026-11-29T00:00:00Z",
        crc_frame_ok=True,
    )
    write_cf32(out_dir / "normalized_cf32.bin", norm.samples)
    write_meta(out_dir / "normalized_meta.json", norm)

    # For demod efficiency, resample normalized IQ back to synthetic rate
    # unless wrong_sample_rate (then use declared wrong rate end-to-end)
    if wrong_sample_rate:
        iq_dec = norm.samples
        dem_rate = decode_rate
    else:
        iq_dec = resample_linear(norm.samples, fs_cap, fs)
        dem_rate = fs

    if wrong_iq_order:
        # conjugate-ish damage already in samples
        pass

    dec = decode_ble1m(
        iq_dec,
        sample_rate=dem_rate,
        symbol_rate=float(params["symbol_rate_hz"]),
        channel_index=int(params["channel_index"]),
        truth_bits=vec.air_bits,
    )

    expect_success = not wrong_iq_order and not wrong_sample_rate
    result = {
        "case": name,
        "expect_success": expect_success,
        "signal": sig_rep,
        "decode_ok": dec.ok,
        "crc_ok": dec.crc_ok,
        "aa": None if dec.access_address is None else f"0x{dec.access_address:08X}",
        "aa_offset_bits": dec.aa_offset_bits,
        "pdu_and_crc_hex": None if dec.pdu_and_crc is None else dec.pdu_and_crc.hex(),
        "expected_pdu_and_crc_hex": vec.pdu_and_crc.hex(),
        "payload_match": bool(
            dec.pdu_and_crc is not None and dec.pdu_and_crc == vec.pdu_and_crc
        ),
        "bit_errors_vs_truth": dec.bit_errors_vs_truth,
        "note": dec.note,
        "snr_db": snr_db,
        "cfo_hz": cfo_hz,
        "amplitude": amp,
        "wrong_iq_order": wrong_iq_order,
        "wrong_sample_rate": wrong_sample_rate,
        "ground_truth_crc_selfcheck": verify_crc(vec.pdu_and_crc),
        "n_air_bits": len(vec.air_bits),
        "fs_synth": fs,
        "fs_cap": fs_cap,
    }
    (out_dir / "result.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    return result


def main() -> int:
    params = load_params(ROOT / "params.json")
    cross_check_scapy()

    cases = [
        ("A_ideal", dict()),
        ("B_noise_snr12", dict(snr_db=12.0)),
        ("C_cfo_5khz", dict(cfo_hz=5e3)),
        ("D_amplitude_0p3", dict(amplitude=0.3)),
        ("E_wrong_iq_order", dict(wrong_iq_order=True)),
        ("E_wrong_sample_rate", dict(wrong_sample_rate=True)),
    ]

    summary = []
    for name, kwargs in cases:
        print(f"=== {name} ===")
        r = run_case(name, params, **kwargs)
        summary.append(r)
        print(
            f"  decode_ok={r['decode_ok']} crc={r['crc_ok']} "
            f"payload_match={r['payload_match']} note={r['note']}"
        )

    # Pass criteria
    pos = [s for s in summary if s["expect_success"]]
    neg = [s for s in summary if not s["expect_success"]]
    pos_ok = all(s["decode_ok"] and s["crc_ok"] and s["payload_match"] for s in pos)
    neg_ok = all(not s["decode_ok"] for s in neg)

    report = {
        "audit_id": "A-2026-122",
        "phase": 5,
        "phy_path": "Fallback D — minimal GFSK + AA + dewhiten + CRC",
        "gr_bluetooth": {
            "attempted": True,
            "usable": False,
            "blockade_class": "H",
            "detail": "No GNU Radio installed on lab host; gr-bluetooth archived (GR 3.7-era). "
            "Full GR ecosystem restore disproportionate for Phase 5. DSP LE path exists in "
            "work/upstream/gr-bluetooth but not runnable here.",
        },
        "libbtbb": {
            "role": "packet/symbol layer after bits — not IQ demod",
            "build": "cmake missing on host — not linked; CRC/path verified via Scapy-compatible Python",
        },
        "positive_pass": pos_ok,
        "negative_pass": neg_ok,
        "phase5_success": pos_ok and neg_ok,
        "cases": summary,
    }
    RESULTS.mkdir(parents=True, exist_ok=True)
    (RESULTS / "PHASE5-SUMMARY.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8"
    )
    print("\nPHASE5 success:", report["phase5_success"])
    return 0 if report["phase5_success"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
