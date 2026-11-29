"""Validate synthetic GFSK IQ before blaming normalizer/PHY."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np


def validate_iq(
    iq: np.ndarray,
    sample_rate: float,
    symbol_rate: float,
    expected_n_bits: int,
    out_json: Path,
) -> dict:
    iq = np.asarray(iq, dtype=np.complex64)
    n = len(iq)
    duration_s = n / sample_rate
    mag = np.abs(iq)
    phase = np.unwrap(np.angle(iq))
    # instantaneous freq
    dphi = np.diff(phase)
    freq = dphi * sample_rate / (2 * np.pi)
    # spectrum peak (baseband)
    spec = np.fft.fftshift(np.fft.fft(iq * np.hanning(n)))
    freqs = np.fft.fftshift(np.fft.fftfreq(n, d=1.0 / sample_rate))
    peak_f = float(freqs[int(np.argmax(np.abs(spec)))])

    report = {
        "n_samples": n,
        "sample_rate_hz": sample_rate,
        "duration_s": duration_s,
        "duration_us": duration_s * 1e6,
        "expected_bits": expected_n_bits,
        "expected_duration_us_at_1Msps": expected_n_bits,  # 1 bit/µs
        "magnitude_mean": float(np.mean(mag)),
        "magnitude_std": float(np.std(mag)),
        "magnitude_min": float(np.min(mag)),
        "magnitude_max": float(np.max(mag)),
        "phase_start_rad": float(phase[0]),
        "phase_end_rad": float(phase[-1]),
        "inst_freq_mean_hz": float(np.mean(freq)),
        "inst_freq_std_hz": float(np.std(freq)),
        "inst_freq_p05_hz": float(np.percentile(freq, 5)),
        "inst_freq_p95_hz": float(np.percentile(freq, 95)),
        "spectrum_peak_hz": peak_f,
        "samples_per_symbol": sample_rate / symbol_rate,
        "checks": {
            "finite": bool(np.isfinite(iq).all()),
            "non_zero": bool(np.mean(mag) > 1e-6),
            "duration_covers_packet": bool(duration_s * symbol_rate >= expected_n_bits * 0.95),
        },
    }
    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return report
