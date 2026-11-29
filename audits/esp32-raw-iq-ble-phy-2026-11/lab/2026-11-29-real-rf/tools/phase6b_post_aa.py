#!/usr/bin/env python3
"""Phase 6B — Post-AA forensics on existing real CAP16 (no new RF).

Uses Phase-5 demod core; sweeps timing/CFO/polarity/whitening channel/bit-slip
around known AA hits. Does not rewrite PHY architecture.
"""
from __future__ import annotations

import json
import struct
import sys
from pathlib import Path

import numpy as np

LAB = Path(__file__).resolve().parents[1]
AUDIT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(AUDIT / "lab/2026-11-29-synthetic/tools")]

from ble_packet import (  # noqa: E402
    ADV_AA,
    ADV_CRC_INIT,
    bits_lsb_first,
    bits_to_bytes,
    dewhiten_bytes,
    verify_crc,
)
from gfsk_demod import decide_bits, find_aa, fm_discriminator  # noqa: E402
from normalizer import normalize_cap16  # noqa: E402

AA_HITS = [
    "R1b_f2402_i159",
    "R1b_f2402_i241",
    "R1c_f2402_i085",
    "R1c_f2402_i114",
    "R1_f2402_i024",
]


def soft_bits(iq: np.ndarray, fs: float, phase: int) -> list[int]:
    sps = int(round(fs / 1e6))
    freq = fm_discriminator(iq)
    freq = freq[phase:]
    n = len(freq) // sps
    if n < 40:
        return []
    soft = freq[: n * sps].reshape(n, sps).mean(axis=1)
    return decide_bits(soft)


def try_pdu(bits: list[int], aa_off: int, ch: int, slip: int) -> dict | None:
    rest = bits[aa_off + 32 + slip :]
    if len(rest) < 40:
        return None
    plain = dewhiten_bytes(bits_to_bytes(rest[: 48 * 8]), ch)
    if len(plain) < 5:
        return None
    length = plain[1] & 0x3F
    if length > 37:
        return None
    need = 2 + length + 3
    if len(plain) < need:
        return {"trunc": True, "length": length, "have": len(plain), "ch": ch, "slip": slip}
    pdu = plain[:need]
    return {
        "trunc": False,
        "crc_ok": verify_crc(pdu, ADV_CRC_INIT),
        "pdu_hex": pdu.hex(),
        "hdr_hex": plain[:2].hex(),
        "length": length,
        "ch": ch,
        "slip": slip,
    }


def forensics_one(tag: str) -> dict:
    raw_path = LAB / "capture" / f"{tag}.raw"
    meta = json.loads((LAB / "metadata" / f"{tag}.json").read_text())
    fs = float(meta.get("sample_rate_hz") or 16e6)
    if not meta.get("sample_rate_hz"):
        # rate code 6 → 16e6
        fs = 16e6
    iq = normalize_cap16(
        raw_path.read_bytes(),
        sample_rate_hz=fs,
        center_frequency_hz=float(meta["freq_mhz"]) * 1e6,
        source_capture_id=tag,
        crc_frame_ok=bool(meta.get("crc_ok", True)),
    ).samples

    # baseline AA
    bits0 = soft_bits(iq, fs, 0)
    aa0 = find_aa(bits0)
    aa_bits = bits_lsb_first(struct.pack("<I", ADV_AA))
    ham = None
    if aa0 >= 0:
        ham = sum(a != b for a, b in zip(bits0[aa0 : aa0 + 32], aa_bits))

    # crop window around AA in sample domain for sweeps
    sps = int(round(fs / 1e6))
    # search AA across phase to get earliest solid hit
    aa_map = []
    for phase in range(sps):
        bits = soft_bits(iq, fs, phase)
        aa = find_aa(bits)
        if aa >= 0:
            aa_map.append({"phase": phase, "aa_off": aa, "n_bits": len(bits)})

    # broad sweeps
    crc_hits = []
    aa_pdu = []
    cfo_grid = list(range(-50000, 50001, 2500))  # ±50 kHz / 2.5 kHz
    phases = list(range(sps))
    for cfo in cfo_grid:
        t = np.arange(len(iq)) / fs
        x = (iq * np.exp(-1j * 2 * np.pi * cfo * t)).astype(np.complex64)
        for conj in (False, True):
            y = np.conj(x) if conj else x
            for phase in phases:
                bits = soft_bits(y, fs, phase)
                if not bits:
                    continue
                # exact + near AA (hamming ≤1) positions
                positions = []
                for i in range(len(bits) - 32):
                    d = sum(a != b for a, b in zip(bits[i : i + 32], aa_bits))
                    if d <= 1:
                        positions.append((i, d))
                for aa_off, d in positions:
                    for ch in range(40):
                        for slip in range(8):
                            r = try_pdu(bits, aa_off, ch, slip)
                            if not r or r.get("trunc"):
                                continue
                            entry = {
                                "cfo_hz": cfo,
                                "conjugate": conj,
                                "phase": phase,
                                "aa_off": aa_off,
                                "aa_hamming": d,
                                **r,
                            }
                            if r.get("crc_ok"):
                                crc_hits.append(entry)
                            elif len(aa_pdu) < 20:
                                aa_pdu.append(entry)

    # soft-quality after AA (baseline phase 0)
    soft_report = {}
    if aa0 >= 0:
        freq = fm_discriminator(iq)
        n = len(freq) // sps
        soft = freq[: n * sps].reshape(n, sps).mean(axis=1)
        post = soft[aa0 + 32 : aa0 + 32 + 64]
        soft_report = {
            "aa_soft_abs_mean": float(np.mean(np.abs(soft[aa0 : aa0 + 32]))),
            "post_aa_soft_abs_mean": float(np.mean(np.abs(post))) if len(post) else None,
            "post_aa_sign_flips": int(np.sum(np.diff(np.sign(post)) != 0)) if len(post) > 1 else None,
            "bits_after_aa": max(0, len(bits0) - aa0 - 32),
        }

    return {
        "tag": tag,
        "fs": fs,
        "freq_mhz": meta["freq_mhz"],
        "sha256": meta.get("sha256"),
        "baseline_aa_off": aa0,
        "baseline_aa_hamming": ham,
        "aa_phase_hits": aa_map[:16],
        "n_aa_phase_hits": len(aa_map),
        "soft_report": soft_report,
        "n_crc_ok": len(crc_hits),
        "crc_hits_sample": crc_hits[:5],
        "n_pdu_candidates_logged": len(aa_pdu),
        "pdu_candidates_sample": aa_pdu[:5],
        "sweep": {
            "cfo_hz_min": min(cfo_grid),
            "cfo_hz_max": max(cfo_grid),
            "cfo_step_hz": 2500,
            "phases": sps,
            "channels": 40,
            "slips": 8,
            "conjugate": True,
            "aa_hamming_max": 1,
        },
    }


def main() -> int:
    out_dir = LAB / "results" / "phase6b"
    out_dir.mkdir(parents=True, exist_ok=True)
    results = []
    any_crc = False
    for tag in AA_HITS:
        if not (LAB / "capture" / f"{tag}.raw").exists():
            continue
        print(f"=== {tag} ===")
        r = forensics_one(tag)
        results.append(r)
        (out_dir / f"{tag}.json").write_text(json.dumps(r, indent=2) + "\n")
        print(
            f"  aa0={r['baseline_aa_off']} ham={r['baseline_aa_hamming']} "
            f"phase_hits={r['n_aa_phase_hits']} crc_ok={r['n_crc_ok']} "
            f"bits_after={r['soft_report'].get('bits_after_aa')}"
        )
        if r["n_crc_ok"]:
            any_crc = True

    summary = {
        "phase": "6B",
        "audit_id": "A-2026-122",
        "new_rf": False,
        "captures": [r["tag"] for r in results],
        "any_crc_valid": any_crc,
        "verdict": (
            "CRC recovered via timing/CFO sweep"
            if any_crc
            else "No CRC-valid PDU across broad post-AA timing/CFO/whitening sweep"
        ),
        "implication": (
            "Likely solvable sync issue"
            if any_crc
            else "AA correlation works; stable 1 Msym/s PDU reconstruction not recovered "
            "by post-AA sync sweeps alone — boundary remains post-AA (G/F), possibly "
            "capture representation / SNR limits"
        ),
        "results": results,
    }
    (out_dir / "PHASE6B-SUMMARY.json").write_text(json.dumps(summary, indent=2) + "\n")
    print("any_crc_valid", any_crc)
    return 0 if True else 1  # forensics always "completes"


if __name__ == "__main__":
    raise SystemExit(main())
