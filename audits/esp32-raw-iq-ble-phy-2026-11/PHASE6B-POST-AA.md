# Phase 6B — Real-RF Post-AA Forensics (A-2026-122)

**Date:** 2026-11-29  
**Scope:** Same audit; **no new RF**; no new PHY architecture; no Phase 7.  
**Lab:** [`lab/2026-11-29-real-rf/results/phase6b/`](lab/2026-11-29-real-rf/results/phase6b/)

## Why this phase

Phase 6 (`845c9be`) established:

```
synthetisch:  IQ → GFSK → AA → PDU → CRC ✓
real RF:      RF → IQ → Normalizer → GFSK → AA ✓ → PDU/CRC ✗
```

Open question is **not** “does PHY work?” but:

> Why does GFSK/timing after the recognized Access Address fail to reach PDU/CRC?

## Method

On existing AA-hit CAP16 files (`R1b_*`, `R1c_*`, `R1_f2402_i024`):

1. Exact AA position (hamming 0 where present)
2. Sample-phase map (0…15 @ 16 MS/s)
3. CFO sweep **±50 kHz / 2.5 kHz**
4. Conjugate on/off
5. Whitening channels **0…39**
6. Bit-slip **0…7** after AA
7. CRC check on reconstructed PDU candidates

Tool: `lab/2026-11-29-real-rf/tools/phase6b_post_aa.py`  
Phase-5 demod core unchanged.

## Result

| Capture | baseline AA | bits after AA | CRC after sweep |
|---------|-------------|---------------|-----------------|
| R1b_f2402_i159 | 314 (ham 0) | 677 | **0** |
| R1b_f2402_i241 | 364 (ham 0) | 627 | **0** |
| R1c_f2402_i085 | phase-dependent | — | **0** |
| R1c_f2402_i114 | 870 (ham 0) | 121 | **0** |
| R1_f2402_i024 | 969 (ham 0) | 22 (trunc) | **0** |

**`any_crc_valid`: false** across the full sweep (`PHASE6B-SUMMARY.json`).

## Interpretation

| Hypothesis | Status after 6B |
|------------|-----------------|
| Solvable by coarse timing/CFO alone | **REJECTED** for this sweep grid |
| Post-AA boundary (G/F) | **Confirmed** |
| Capture/SNR/representation may limit stable 1 Msym/s PDU | **INFERENCE** — next hypothesis |

AA correlation remains FACT; stable PDU reconstruction was **not** recovered by post-AA sync sweeps alone.

## Claims

| ID | Update |
|----|--------|
| C-PHY-015 | remains HYPOTHESIS |
| C-PHY-017 | FACT — broad post-AA timing/CFO/whitening sweep on stored AA-hit captures yields **no** CRC-valid PDU |

## STOP

Phase 6B complete. Do **not** auto-start Phase 7 / more RF campaigns. Next work (if any) needs an explicit brief (e.g. CAP20, matched-filter, or representation hypothesis) — still without greenfield PHY rewrite unless a concrete gap is FACT.
