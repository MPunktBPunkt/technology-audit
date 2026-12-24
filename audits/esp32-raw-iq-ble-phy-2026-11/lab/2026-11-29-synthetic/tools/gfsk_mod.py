"""BLE 1M GFSK modulator (synthetic). Parameters from params.json / cited sources."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np


def gaussian_pulse(bt: float, sps: int, span_symbols: int = 3) -> np.ndarray:
    """Unit-energy-ish Gaussian filter for GFSK; BT = bandwidth·bit-period product."""
    # Standard discrete approximation used in SDR labs
    t = np.arange(-span_symbols * sps, span_symbols * sps + 1) / sps
    # sigma from BT: BT = B·T, B = 1/(σ√(2π)·2√(2ln2)) style — use common form:
    # h(t) ∝ exp(-t²/(2σ²)) with σ = √(ln2)/(2π·BT)
    sigma = np.sqrt(np.log(2)) / (2 * np.pi * bt)
    g = np.exp(-0.5 * (t / sigma) ** 2)
    g /= np.sum(g)
    return g.astype(np.float64)


def modulate_gfsk(
    bits: list[int] | np.ndarray,
    sample_rate: float,
    symbol_rate: float = 1e6,
    bt: float = 0.5,
    freq_dev_hz: float = 250e3,
    amplitude: float = 0.8,
    phase0: float = 0.0,
    cfo_hz: float = 0.0,
) -> np.ndarray:
    bits = np.asarray(bits, dtype=np.float64)
    sps = int(round(sample_rate / symbol_rate))
    if abs(sample_rate / symbol_rate - sps) > 1e-9:
        raise ValueError(f"sample_rate/symbol_rate must be integer sps, got {sample_rate/symbol_rate}")

    # NRZ: 1 → +1, 0 → -1 (BLE: binary one = positive freq deviation)
    nrz = 2.0 * bits - 1.0
    up = np.repeat(nrz, sps)
    g = gaussian_pulse(bt, sps)
    freq_inst = np.convolve(up, g, mode="same") * freq_dev_hz
    freq_inst = freq_inst + cfo_hz
    phase = phase0 + 2.0 * np.pi * np.cumsum(freq_inst) / sample_rate
    return (amplitude * np.exp(1j * phase)).astype(np.complex64)


def add_awgn(iq: np.ndarray, snr_db: float, seed: int) -> np.ndarray:
    rng = np.random.default_rng(seed)
    p_sig = float(np.mean(np.abs(iq) ** 2))
    p_noise = p_sig / (10 ** (snr_db / 10.0))
    noise = np.sqrt(p_noise / 2) * (
        rng.standard_normal(len(iq)) + 1j * rng.standard_normal(len(iq))
    )
    return (iq + noise.astype(np.complex64)).astype(np.complex64)


def resample_linear(iq: np.ndarray, src_rate: float, dst_rate: float) -> np.ndarray:
    if src_rate == dst_rate:
        return iq.astype(np.complex64)
    n_dst = int(round(len(iq) * dst_rate / src_rate))
    t_src = np.arange(len(iq)) / src_rate
    t_dst = np.arange(n_dst) / dst_rate
    re = np.interp(t_dst, t_src, iq.real)
    im = np.interp(t_dst, t_src, iq.imag)
    return (re + 1j * im).astype(np.complex64)


def load_params(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))
