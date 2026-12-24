# SYNTHETIC-BLE-RESULT — Phase 5 (A-2026-122)

**Date:** 2026-11-29  
**Lab:** [`lab/2026-11-29-synthetic/`](lab/2026-11-29-synthetic/)  
**Verdict:** **PASS** — known ADV_IND → GFSK IQ → CAP16-like `(I,-Q)` int8 → Normalizer → Fallback-D demod → **CRC-valid identical PDU**

## Leitfrage (Phase 5)

> How far with OSS PHY, and what minimal adapter/DSP must we write?

| Piece | Result |
|-------|--------|
| Test vector + CRC | Own Python (Scapy-compatible CRC-24) — **FACT** |
| GFSK modulator | Own (BT=0.5, Δf=±250 kHz, cited) — **FACT** |
| Normalizer | Own CAP16 `(I,-Q)` int8 ↔ cf32 — **FACT** |
| gr-bluetooth | **Blocked (class H)** — no GNU Radio on host; archived GR3.7 — not used |
| libbtbb | Role confirmed: **post-demod**; cmake absent — CRC path mirrored in Python |
| Demod | **Fallback D** minimal FM disc. + sps integrate + AA + dewhiten + CRC |

**How much new software?** Normalizer (**B**) + small GFSK front-end (**D**). Not full PHY (**E**). gr-bluetooth port (**C**) deferred until GR available or isolated DSP extract justified.

## Pipeline proved

```
Known ADV_IND (AA=0x8E89BED6, CRC=38fb8b)
  → GFSK @ 8 MS/s (8 sps)
  → resample → 80 MS/s
  → CAP16-like (I,-Q) int8
  → Normalizer → complex64
  → resample → 8 MS/s
  → Fallback-D demod
  → CRC VALID + payload match
```

## Test matrix

| Case | Intent | decode+CRC+match |
|------|--------|------------------|
| A_ideal | clean | **PASS** |
| B_noise_snr12 | AWGN SNR 12 dB, seed derived | **PASS** |
| C_cfo_5khz | +5 kHz CFO | **PASS** |
| D_amplitude_0p3 | lower amplitude | **PASS** |
| E_wrong_iq_order | (I,+Q) instead of (I,−Q) | **FAIL as required** (AA not found) |
| E_wrong_sample_rate | declare fs/2 | **FAIL as required** (AA not found) |

Artefacts: `lab/2026-11-29-synthetic/results/PHASE5-SUMMARY.json` and per-case dirs.

## Stop

Phase 5 **STOP** after success — **no** real ESP32 RF in this step.
