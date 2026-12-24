"""Minimal BLE 1M GFSK demodulator — Fallback D (IQ → bits only).

Not a full PHY rewrite: frequency discriminator + fixed-sps symbol decisions +
AA search + dewhiten + CRC. Closes the gap that libbtbb / gr-bluetooth leave
when IQ demod is unavailable.
"""
from __future__ import annotations

import struct
from dataclasses import dataclass

import numpy as np

from ble_packet import (
    ADV_AA,
    ADV_CRC_INIT,
    bits_lsb_first,
    bits_to_bytes,
    dewhiten_bytes,
    verify_crc,
)


@dataclass
class DecodeResult:
    ok: bool
    access_address: int | None
    pdu_and_crc: bytes | None
    crc_ok: bool
    bit_errors_vs_truth: int | None
    n_bits: int
    aa_offset_bits: int | None
    note: str


def fm_discriminator(iq: np.ndarray) -> np.ndarray:
    """Instantaneous frequency proxy via phase difference."""
    # x[n] * conj(x[n-1]) → angle
    prod = iq[1:] * np.conj(iq[:-1])
    return np.angle(prod).astype(np.float64)


def soft_symbols(freq: np.ndarray, sps: int) -> np.ndarray:
    """Integrate sps samples per symbol (matched to rectangular eye after Gaussian TX)."""
    n_sym = len(freq) // sps
    freq = freq[: n_sym * sps]
    return freq.reshape(n_sym, sps).mean(axis=1)


def decide_bits(soft: np.ndarray) -> list[int]:
    # Positive freq → 1, negative → 0 (BLE convention)
    return [1 if s >= 0 else 0 for s in soft]


def find_aa(bits: list[int], aa: int = ADV_AA) -> int:
    aa_bits = bits_lsb_first(struct.pack("<I", aa))
    n = len(aa_bits)
    for i in range(0, len(bits) - n):
        if bits[i : i + n] == aa_bits:
            return i
    return -1


def decode_ble1m(
    iq: np.ndarray,
    sample_rate: float,
    symbol_rate: float = 1e6,
    channel_index: int = 37,
    truth_bits: list[int] | None = None,
) -> DecodeResult:
    sps = int(round(sample_rate / symbol_rate))
    if sps < 2:
        return DecodeResult(
            False, None, None, False, None, 0, None, f"sps={sps} too low"
        )

    freq = fm_discriminator(iq)
    soft = soft_symbols(freq, sps)
    bits = decide_bits(soft)

    # Preamble is 8 bits before AA; search AA in bit stream
    aa_off = find_aa(bits)
    if aa_off < 0:
        ber = None
        if truth_bits is not None:
            m = min(len(bits), len(truth_bits))
            ber = sum(int(a != b) for a, b in zip(bits[:m], truth_bits[:m]))
        return DecodeResult(
            False, None, None, False, ber, len(bits), None, "AA not found"
        )

    # After AA: whitened PDU+CRC
    rest = bits[aa_off + 32 :]
    # Need at least header (16) + min payload; try lengths from header after dewhiten
    # Take up to 2+37+3 = 42 bytes = 336 bits
    max_bits = min(len(rest), 42 * 8)
    rest = rest[:max_bits]
    if len(rest) < 16:
        return DecodeResult(
            False, ADV_AA, None, False, None, len(bits), aa_off, "truncated after AA"
        )

    whitened = bits_to_bytes(rest)
    plain = dewhiten_bytes(whitened, channel_index)
    if len(plain) < 5:
        return DecodeResult(
            False, ADV_AA, None, False, None, len(bits), aa_off, "short PDU"
        )

    hdr1 = plain[1]
    length = hdr1 & 0x3F
    need = 2 + length + 3
    if len(plain) < need:
        return DecodeResult(
            False,
            ADV_AA,
            plain,
            False,
            None,
            len(bits),
            aa_off,
            f"need {need} bytes have {len(plain)}",
        )

    pdu_crc = plain[:need]
    crc_ok = verify_crc(pdu_crc, ADV_CRC_INIT)
    ber = None
    if truth_bits is not None:
        # align truth at aa_off - 8 if preamble present
        start = max(0, aa_off - 8)
        m = min(len(bits) - start, len(truth_bits))
        # compare from preamble if possible
        t0 = 0 if start == aa_off - 8 else aa_off  # rough
        if aa_off >= 8:
            m = min(len(bits) - (aa_off - 8), len(truth_bits))
            ber = sum(
                int(a != b)
                for a, b in zip(bits[aa_off - 8 : aa_off - 8 + m], truth_bits[:m])
            )
        else:
            ber = None

    return DecodeResult(
        ok=crc_ok,
        access_address=ADV_AA,
        pdu_and_crc=pdu_crc,
        crc_ok=crc_ok,
        bit_errors_vs_truth=ber,
        n_bits=len(bits),
        aa_offset_bits=aa_off,
        note="crc_ok" if crc_ok else "crc_fail",
    )
