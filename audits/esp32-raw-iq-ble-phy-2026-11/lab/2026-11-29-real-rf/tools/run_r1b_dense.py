#!/usr/bin/env python3
"""Dense R1b at 2402 MHz: native-rate demod + optional CFO / bit-invert (minimal)."""
from __future__ import annotations

import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

LAB = Path(__file__).resolve().parents[1]
AUDIT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(AUDIT / "lab/2026-11-29-synthetic/tools"))

from espsdr_cap import RATE_HZ, cap16, cmd, open_port  # noqa: E402
from gfsk_demod import decode_ble1m  # noqa: E402
from normalizer import normalize_cap16  # noqa: E402

CAP, META, RES = LAB / "capture", LAB / "metadata", LAB / "results"


def try_decode(iq: np.ndarray, fs: float) -> dict:
    """Minimal search: CFO grid + polarity. Same demod core as Phase 5."""
    best = {"ok": False, "note": "none"}
    t = np.arange(len(iq)) / fs
    for cfo in (0.0, 5e3, -5e3, 10e3, -10e3, 20e3, -20e3):
        rot = np.exp(-1j * 2 * np.pi * cfo * t).astype(np.complex64)
        for conj in (False, True):
            x = iq * rot
            if conj:
                x = np.conj(x)
            for ch in (37, 38, 39):
                dec = decode_ble1m(x, sample_rate=fs, channel_index=ch)
                cand = {
                    "ok": dec.ok,
                    "crc_ok": dec.crc_ok,
                    "aa": None if dec.access_address is None else f"0x{dec.access_address:08X}",
                    "aa_offset_bits": dec.aa_offset_bits,
                    "pdu_and_crc_hex": None if dec.pdu_and_crc is None else dec.pdu_and_crc.hex(),
                    "note": dec.note,
                    "cfo_hz": cfo,
                    "conjugate": conj,
                    "channel_index": ch,
                }
                if cand["ok"]:
                    return cand
                if cand["aa"] and (
                    not best.get("aa")
                    or (cand.get("aa_offset_bits") or 0) < (best.get("aa_offset_bits") or 10**9)
                ):
                    # prefer AA earlier in window (more room for PDU)
                    best = cand
    return best


def main() -> int:
    for d in (CAP, META, RES):
        d.mkdir(parents=True, exist_ok=True)
    port, n, rate, freq = "/dev/ttyACM1", 16380, 6, 2402
    fs = RATE_HZ[rate]
    repeats = 300
    ser = open_port(port)
    print(cmd(ser, "INFO"), cmd(ser, "VERSION?"))
    assert cmd(ser, f"FREQ {freq}") == "OK"
    summary = {
        "case": "R1b_dense_2402",
        "started": datetime.now(timezone.utc).isoformat(),
        "n": n,
        "rate": rate,
        "fs": fs,
        "freq_mhz": freq,
        "repeats": repeats,
        "aa_hits": [],
        "first_crc_valid": None,
        "runs_ok_cap": 0,
    }
    for i in range(repeats):
        tag = f"R1b_f{freq}_i{i:03d}"
        raw_path = CAP / f"{tag}.raw"
        r = cap16(
            ser,
            n,
            rate,
            raw_path,
            {
                "freq_mhz": freq,
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "tag": tag,
                "board_mac": "68:b6:b3:29:33:9c",
                "esp_sdr_commit": "3ab3b65bb62f2d9427ee33c2c3b627427e729294",
            },
        )
        (META / f"{tag}.json").write_text(json.dumps(r, indent=2) + "\n")
        if not r.get("ok"):
            continue
        summary["runs_ok_cap"] += 1
        norm = normalize_cap16(
            raw_path.read_bytes(),
            sample_rate_hz=fs,
            center_frequency_hz=freq * 1e6,
            source_capture_id=tag,
            crc_frame_ok=True,
        )
        best = try_decode(norm.samples, fs)
        if best.get("aa") or best.get("ok"):
            summary["aa_hits"].append({"tag": tag, **best})
            print(tag, best)
        if best.get("ok"):
            summary["first_crc_valid"] = {"tag": tag, **best}
            print("*** CRC VALID ***", tag)
            break
        if i % 50 == 0:
            print(f"... {i}/{repeats} caps ok={summary['runs_ok_cap']} aa_hits={len(summary['aa_hits'])}")
    ser.close()
    summary["ended"] = datetime.now(timezone.utc).isoformat()
    summary["phase6_pass"] = summary["first_crc_valid"] is not None
    (RES / "R1b-SUMMARY.json").write_text(json.dumps(summary, indent=2) + "\n")
    print("phase6_pass", summary["phase6_pass"], "aa_hits", len(summary["aa_hits"]))
    return 0 if summary["phase6_pass"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
