#!/usr/bin/env python3
"""Phase 6 R1: many CAP16 bursts while host LE advertises; decode via Phase-5 pipeline."""
from __future__ import annotations

import hashlib
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

LAB = Path(__file__).resolve().parents[1]  # .../lab/2026-11-29-real-rf
AUDIT = Path(__file__).resolve().parents[3]  # .../esp32-raw-iq-ble-phy-2026-11
SYNTH = AUDIT / "lab/2026-11-29-synthetic/tools"
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(SYNTH))

from espsdr_cap import RATE_HZ, cap16, cmd, open_port  # noqa: E402
from gfsk_demod import decode_ble1m  # noqa: E402
from gfsk_mod import resample_linear  # noqa: E402
from normalizer import normalize_cap16  # noqa: E402

CAP = LAB / "capture"
META = LAB / "metadata"
ANA = LAB / "analysis"
RES = LAB / "results"
HASHES = LAB / "hashes"


def analyze(iq: np.ndarray, fs: float) -> dict:
    mag = np.abs(iq)
    med = float(np.median(mag)) + 1e-9
    return {
        "duration_us": len(iq) / fs * 1e6,
        "mag_mean": float(np.mean(mag)),
        "mag_max": float(np.max(mag)),
        "mag_std": float(np.std(mag)),
        "active_frac": float(np.mean(mag > med * 3)),
    }


def decode_one(raw: bytes, fs: float, freq_mhz: int) -> dict:
    norm = normalize_cap16(
        raw,
        sample_rate_hz=fs,
        center_frequency_hz=freq_mhz * 1e6,
        source_capture_id="campaign",
        crc_frame_ok=True,
    )
    analysis = analyze(norm.samples, fs)
    iq8 = resample_linear(norm.samples, fs, 8e6)
    best = None
    for ch in (37, 38, 39):
        # Map freq to expected channel roughly
        dec = decode_ble1m(iq8, sample_rate=8e6, channel_index=ch)
        cand = {
            "channel_index": ch,
            "ok": dec.ok,
            "crc_ok": dec.crc_ok,
            "aa": None if dec.access_address is None else f"0x{dec.access_address:08X}",
            "aa_offset_bits": dec.aa_offset_bits,
            "pdu_and_crc_hex": None if dec.pdu_and_crc is None else dec.pdu_and_crc.hex(),
            "note": dec.note,
        }
        if best is None or (cand["ok"] and not best["ok"]) or (
            cand["aa"] and not best.get("aa")
        ):
            best = cand
        if cand["ok"]:
            best = cand
            break
    return {"analysis": analysis, "best": best}


def main() -> int:
    for d in (CAP, META, ANA, RES, HASHES):
        d.mkdir(parents=True, exist_ok=True)

    port = "/dev/ttyACM1"
    n, rate = 16380, 6  # ~1024 µs @ 16 MS/s
    freqs = [2402, 2426, 2480]  # BLE adv channels 37/38/39
    repeats = 40  # per frequency

    ser = open_port(port)
    info = cmd(ser, "INFO")
    ver = cmd(ser, "VERSION?")
    print("INFO", info)
    print("VERSION", ver)

    summary = {
        "started": datetime.now(timezone.utc).isoformat(),
        "port": port,
        "info": info,
        "version": ver,
        "n": n,
        "rate": rate,
        "sample_rate_hz": RATE_HZ[rate],
        "sender": {
            "host": "192.168.178.108",
            "hci": "hci0",
            "bdaddr": "C0:B8:83:34:F4:62",
            "alias": "A122-BLE1M",
            "phy": "BLE 1M advertising (btmgmt advertising on)",
            "access_address_expected": "0x8E89BED6",
        },
        "phase5_commit": (LAB / "control/phase5-commit.txt").read_text().strip(),
        "runs": [],
        "first_crc_valid": None,
    }

    hashes = {}
    for freq in freqs:
        assert cmd(ser, f"FREQ {freq}") == "OK"
        time.sleep(0.05)
        for i in range(repeats):
            tag = f"R1_f{freq}_i{i:03d}"
            raw_path = CAP / f"{tag}.raw"
            meta_extra = {
                "freq_mhz": freq,
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "tag": tag,
                "board_mac": "68:b6:b3:29:33:9c",
                "esp_sdr_commit": "3ab3b65bb62f2d9427ee33c2c3b627427e729294",
            }
            r = cap16(ser, n, rate, raw_path, meta_extra)
            (META / f"{tag}.json").write_text(json.dumps(r, indent=2) + "\n")
            if not r.get("ok"):
                summary["runs"].append({"tag": tag, "cap_ok": False, "reply": r.get("reply")})
                continue
            hashes[tag] = r["sha256"]
            raw = raw_path.read_bytes()
            dec = decode_one(raw, RATE_HZ[rate], freq)
            (ANA / f"{tag}_analysis.json").write_text(
                json.dumps(dec["analysis"], indent=2) + "\n"
            )
            (RES / f"{tag}_decode.json").write_text(json.dumps(dec, indent=2) + "\n")
            entry = {
                "tag": tag,
                "cap_ok": True,
                "cap_us": r["cap_us"],
                "sha256": r["sha256"],
                "analysis": dec["analysis"],
                "best": dec["best"],
            }
            summary["runs"].append(entry)
            print(
                f"{tag} cap_us={r['cap_us']} active={dec['analysis']['active_frac']:.3f} "
                f"best={dec['best']}"
            )
            if dec["best"] and dec["best"].get("ok") and summary["first_crc_valid"] is None:
                summary["first_crc_valid"] = entry
                print("*** FIRST CRC-VALID REAL RF DECODE ***")
                # STOP after first PASS per brief
                break
        if summary["first_crc_valid"]:
            break

    ser.close()
    summary["ended"] = datetime.now(timezone.utc).isoformat()
    summary["n_runs"] = len(summary["runs"])
    summary["phase6_pass"] = summary["first_crc_valid"] is not None
    (RES / "R1-SUMMARY.json").write_text(json.dumps(summary, indent=2) + "\n")
    (HASHES / "sha256.json").write_text(json.dumps(hashes, indent=2) + "\n")
    print("phase6_pass", summary["phase6_pass"])
    return 0 if summary["phase6_pass"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
