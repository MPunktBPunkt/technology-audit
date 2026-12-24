"""Pass real CAP16 through Phase-5 normalizer + GFSK (unchanged)."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]  # audit root
SYNTH_TOOLS = ROOT / "lab/2026-11-29-synthetic/tools"
sys.path.insert(0, str(SYNTH_TOOLS))

from gfsk_demod import decode_ble1m  # noqa: E402
from gfsk_mod import resample_linear  # noqa: E402
from normalizer import normalize_cap16, write_cf32  # noqa: E402


def analyze_iq(iq: np.ndarray, fs: float) -> dict:
    mag = np.abs(iq)
    # rough activity: fraction above median*3
    med = float(np.median(mag)) + 1e-9
    active = mag > (med * 3)
    # spectrum peak
    n = len(iq)
    win = iq * np.hanning(n)
    spec = np.fft.fftshift(np.fft.fft(win))
    freqs = np.fft.fftshift(np.fft.fftfreq(n, d=1.0 / fs))
    peak_i = int(np.argmax(np.abs(spec)))
    return {
        "n": n,
        "fs": fs,
        "duration_us": n / fs * 1e6,
        "mag_mean": float(np.mean(mag)),
        "mag_std": float(np.std(mag)),
        "mag_max": float(np.max(mag)),
        "active_frac": float(np.mean(active)),
        "spectrum_peak_hz": float(freqs[peak_i]),
        "spectrum_peak_db": float(20 * np.log10(np.abs(spec[peak_i]) + 1e-12)),
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", type=Path, required=True)
    ap.add_argument("--meta", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--wrong-iq", action="store_true")
    ap.add_argument("--wrong-rate", action="store_true")
    ap.add_argument("--demod-rate", type=float, default=8e6, help="rate fed to Phase-5 demod")
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)

    meta = json.loads(args.meta.read_text())
    fs = float(meta["sample_rate_hz"])
    raw = args.raw.read_bytes()
    if args.wrong_iq:
        arr = np.frombuffer(raw, dtype=np.int8).copy()
        i = arr[0::2].copy()
        neg_q = arr[1::2].copy()
        arr[1::2] = -neg_q  # store +Q instead of -Q
        raw = arr.tobytes()

    decode_fs = fs / 2 if args.wrong_rate else fs
    norm = normalize_cap16(
        raw,
        sample_rate_hz=decode_fs,
        center_frequency_hz=float(meta["freq_mhz"]) * 1e6,
        source_capture_id=args.raw.name,
        timestamp_host=meta.get("timestamp", ""),
        crc_frame_ok=bool(meta.get("crc_ok")),
    )
    write_cf32(args.out / "normalized_cf32.bin", norm.samples)
    analysis = analyze_iq(norm.samples, decode_fs)
    (args.out / "signal_analysis.json").write_text(json.dumps(analysis, indent=2) + "\n")

    # Resample to Phase-5 demod rate (8 MS/s) unless wrong-rate case
    if args.wrong_rate:
        iq_dec = norm.samples
        dem_rate = decode_fs
    else:
        iq_dec = resample_linear(norm.samples, fs, args.demod_rate)
        dem_rate = args.demod_rate

    # Try advertising channels' whitening indices 37/38/39
    results = []
    for ch in (37, 38, 39):
        dec = decode_ble1m(iq_dec, sample_rate=dem_rate, channel_index=ch)
        results.append(
            {
                "channel_index": ch,
                "ok": dec.ok,
                "crc_ok": dec.crc_ok,
                "aa": None if dec.access_address is None else f"0x{dec.access_address:08X}",
                "aa_offset_bits": dec.aa_offset_bits,
                "pdu_and_crc_hex": None if dec.pdu_and_crc is None else dec.pdu_and_crc.hex(),
                "note": dec.note,
                "n_bits": dec.n_bits,
            }
        )

    best = max(results, key=lambda r: (r["ok"], r["crc_ok"], r["aa"] is not None))
    out = {
        "raw": str(args.raw),
        "meta": meta,
        "analysis": analysis,
        "wrong_iq": args.wrong_iq,
        "wrong_rate": args.wrong_rate,
        "demod_rate": dem_rate,
        "channels": results,
        "best": best,
        "phase5_pipeline": "normalizer + gfsk_demod (unchanged)",
    }
    (args.out / "decode_result.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({"best": best, "analysis": analysis}, indent=2))


if __name__ == "__main__":
    main()
