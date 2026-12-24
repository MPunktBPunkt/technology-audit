"""ESP-SDR-like int8 CAP16 samples → normalized complex64 (+ metadata).

No BLE demodulation. Deterministic, reversible (within int8 quantization).
"""
from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path

import numpy as np


@dataclass
class NormalizedIQ:
    samples: np.ndarray  # complex64
    sample_rate_hz: float
    center_frequency_hz: float
    timestamp_host: str
    iq_from_cap_convention: str
    source_capture_id: str
    crc_frame_ok: bool
    n_samples: int

    def meta_dict(self) -> dict:
        d = asdict(self)
        d.pop("samples")
        return d


def complex_to_cap16_iq(
    iq: np.ndarray,
    amplitude_scale: float = 127.0,
) -> np.ndarray:
    """Map complex float → interleaved int8 pairs in ESP-SDR CAP16 convention (I, -Q).

    FACT from A-2026-121: stored as (I, −Q) int8.
    """
    iq = np.asarray(iq, dtype=np.complex64)
    # scale peak to avoid clipping unless already small
    peak = float(np.max(np.abs(iq))) or 1.0
    scaled = iq / peak * (amplitude_scale / 128.0 * 127.0)
    i = np.clip(np.rint(scaled.real), -128, 127).astype(np.int8)
    q = np.clip(np.rint(scaled.imag), -128, 127).astype(np.int8)
    # store (I, -Q)
    out = np.empty(i.size * 2, dtype=np.int8)
    out[0::2] = i
    out[1::2] = -q
    return out


def cap16_iq_to_complex(raw: np.ndarray | bytes) -> np.ndarray:
    """Inverse of CAP16 (I, −Q) int8 → complex(I, Q) float in [-1,1)."""
    raw = np.frombuffer(bytes(raw), dtype=np.int8)
    if raw.size % 2:
        raise ValueError("odd number of int8 samples")
    i = raw[0::2].astype(np.float32)
    neg_q = raw[1::2].astype(np.float32)
    q = -neg_q
    return (i + 1j * q) / 128.0


def normalize_cap16(
    raw: np.ndarray | bytes,
    sample_rate_hz: float,
    center_frequency_hz: float,
    source_capture_id: str,
    timestamp_host: str = "synthetic",
    crc_frame_ok: bool = True,
) -> NormalizedIQ:
    samples = cap16_iq_to_complex(raw).astype(np.complex64)
    return NormalizedIQ(
        samples=samples,
        sample_rate_hz=float(sample_rate_hz),
        center_frequency_hz=float(center_frequency_hz),
        timestamp_host=timestamp_host,
        iq_from_cap_convention="(I,-Q)_int8",
        source_capture_id=source_capture_id,
        crc_frame_ok=crc_frame_ok,
        n_samples=int(samples.size),
    )


def write_cf32(path: Path, samples: np.ndarray) -> None:
    path.write_bytes(np.asarray(samples, dtype=np.complex64).tobytes())


def write_meta(path: Path, norm: NormalizedIQ) -> None:
    path.write_text(json.dumps(norm.meta_dict(), indent=2) + "\n", encoding="utf-8")
