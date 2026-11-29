"""Minimal ESP-SDR CAP16 client (protocol.md) — reuse Phase-5 normalizer/demod only."""
from __future__ import annotations

import argparse
import hashlib
import json
import struct
import time
import zlib
from pathlib import Path

import serial

# S3 rate codes (ring_capture_rate_hz for non-C6): 0→80e6, 1→40e6, 6→16e6
RATE_HZ = {0: 80_000_000, 1: 40_000_000, 6: 16_000_000}


def open_port(path: str, baud: int = 115200) -> serial.Serial:
    # Native USB ACM ignores baud; keep 115200.
    ser = serial.Serial(path, baud, timeout=2.0)
    ser.reset_input_buffer()
    return ser


def cmd(ser: serial.Serial, line: str, wait: float = 0.15) -> str:
    ser.reset_input_buffer()
    ser.write((line.rstrip() + "\n").encode())
    time.sleep(wait)
    # Read one text line
    raw = b""
    t0 = time.time()
    while time.time() - t0 < 3.0:
        chunk = ser.read(1)
        if not chunk:
            if raw.endswith(b"\n") or raw:
                break
            continue
        raw += chunk
        if raw.endswith(b"\n"):
            break
    return raw.decode(errors="replace").strip()


def cap16(
    ser: serial.Serial,
    n: int,
    rate: int,
    out_raw: Path,
    meta: dict,
) -> dict:
    reply = cmd(ser, f"CAP16 {n} {rate}", wait=0.05)
    # Expect: DATA <n> <crc32-hex> <us>
    if not reply.startswith("DATA "):
        return {"ok": False, "reply": reply, **meta}
    parts = reply.split()
    if len(parts) < 4:
        return {"ok": False, "reply": reply, **meta}
    samples = int(parts[1])
    crc_hex = parts[2]
    cap_us = int(parts[3])
    nbytes = samples * 2
    payload = b""
    t0 = time.time()
    while len(payload) < nbytes and time.time() - t0 < 10.0:
        payload += ser.read(nbytes - len(payload))
    crc_calc = zlib.crc32(payload) & 0xFFFFFFFF
    crc_ok = f"{crc_calc:08x}" == crc_hex.lower()
    out_raw.write_bytes(payload)
    sha = hashlib.sha256(payload).hexdigest()
    result = {
        "ok": crc_ok and len(payload) == nbytes,
        "header": reply,
        "samples": samples,
        "crc_hex": crc_hex,
        "crc_calc": f"{crc_calc:08x}",
        "crc_ok": crc_ok,
        "cap_us": cap_us,
        "nbytes": nbytes,
        "got": len(payload),
        "sha256": sha,
        "raw": str(out_raw.name),
        "command": f"CAP16 {n} {rate}",
        "rate_code": rate,
        "sample_rate_hz": RATE_HZ.get(rate),
        **meta,
    }
    return result


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", default="/dev/ttyACM1")
    ap.add_argument("--freq", type=int, required=True)
    ap.add_argument("--n", type=int, default=16380)
    ap.add_argument("--rate", type=int, default=6)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--tag", default="cap")
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    ser = open_port(args.port)
    info = cmd(ser, "INFO")
    ver = cmd(ser, "VERSION?")
    assert cmd(ser, f"FREQ {args.freq}") == "OK"
    raw_path = args.out / f"{args.tag}_n{args.n}_rate{args.rate}_f{args.freq}.raw"
    meta = {
        "port": args.port,
        "freq_mhz": args.freq,
        "info": info,
        "version": ver,
        "board_mac": "68:b6:b3:29:33:9c",
        "esp_sdr_commit": "3ab3b65bb62f2d9427ee33c2c3b627427e729294",
    }
    r = cap16(ser, args.n, args.rate, raw_path, meta)
    (args.out / f"{raw_path.stem}.json").write_text(json.dumps(r, indent=2) + "\n")
    print(json.dumps(r, indent=2))
    ser.close()


if __name__ == "__main__":
    main()
