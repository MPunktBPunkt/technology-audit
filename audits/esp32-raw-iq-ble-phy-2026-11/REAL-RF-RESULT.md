# REAL-RF-RESULT — Phase 6 (A-2026-122)

**Date:** 2026-11-29  
**Lab:** [`lab/2026-11-29-real-rf/`](lab/2026-11-29-real-rf/)  
**Verdict:** **NO CRC-VALID PASS** — Phase-6 STOP (`845c9be`) stands.  
**Follow-on:** Phase **6B** post-AA forensics → [`PHASE6B-POST-AA.md`](PHASE6B-POST-AA.md) (no CRC; sync-only REJECTED for grid).

## Leitfrage

> How far does real ESP32-S3 .88 BLE-1M RF go through the Phase-5 pipeline, and where is the first real limit?

| Stage | Result |
|-------|--------|
| R0 Phase-5 synthetic control | **PASS** @ commit `0a2fd40` |
| Host LE advertising | **ON** (`hci0` `C0:B8:83:34:F4:62`, alias A122-BLE1M) |
| CAP16 16380 @ rate 6 (16 MS/s) ~1026 µs | **CRC-valid frames** (A-2026-121 path) |
| Normalizer `(I,-Q)` int8 → cf32 | **OK** |
| GFSK → ADV AA `0x8E89BED6` | **FOUND** (multiple captures) |
| Full PDU + CRC valid | **NOT achieved** |

## Hardware / config

| Item | Value |
|------|-------|
| Board | ESP32-S3 `.88` MAC `68:b6:b3:29:33:9c` |
| Port | `/dev/ttyACM1` native USB |
| Firmware | esp-sdr@`3ab3b65` |
| CAP | `CAP16 16380 6` → 16 MS/s, ~1026 µs |
| CF | primarily **2402 MHz** (ch 37); also 2426/2480 in R1 |
| IQ | `(I,-Q)` int8 (A-2026-121 FACT) |
| Pipeline | Phase-5 normalizer + `gfsk_demod` **unchanged** (+ allowed CFO/phase search) |
| Sender | Host Proxmox `192.168.178.108` Intel hci0 LE advertising |

## Test matrix

| Case | Result |
|------|--------|
| R0 synthetic | CRC valid |
| R1 multi-freq CAP | AA once truncated (`R1_f2402_i024`); no CRC |
| R1b dense 300×2402 | **2× AA + PDU candidate, CRC fail** (`i159`,`i241`) |
| R1c + sample-phase | **2× AA, CRC fail** |
| R5 ADV off 30× | **0/30 AA** |
| R6 wrong I/Q on AA-hit | AA not found |
| R7 wrong sample rate | AA not found |

## Strongest positive evidence

- Exact AA match (32/32) + preamble-like bits on `R1b_f2402_i159`  
  SHA-256: `c5563d17605f9bd86422e83483f1530c313bf0e544882bc1f03ea1add44d8ebe`
- Same AA pattern on independent captures while advertising on
- AA absent when advertising off (R5)

## Failure classification

| Field | Value |
|-------|-------|
| Observed | AA found; dewhitened PDU length-plausible; **CRC never valid** |
| Last working stage | Access Address detection on real CAP16 |
| First failing stage | PDU bit recovery → CRC |
| Class | **G** (GFSK demod quality / symbol fidelity after AA) with **F** (timing) contribution; earlier **C** (window edge) on truncated hit |
| Not | A (no RF) — contradicted by AA + R5; E (normalizer) — Phase-5 path intact; full PHY rewrite |

## Claims (Phase 6)

| ID | Status |
|----|--------|
| C-PHY-013 | **FACT** — real CAP consumable by Phase-5 normalizer |
| C-PHY-014 | **FACT** — pipeline reaches BLE packet **candidate** (AA) |
| C-PHY-015 | **HYPOTHESIS** (unchanged) — CRC-valid real packet **not** shown |
| C-PHY-016 | **UNKNOWN** — no CRC payload to correlate |

## Retention

In-repo: key AA-hit + R5 sample raws (`capture/RETENTION.md`). Full ~600-cap dumps live under gitignored `_bulk_excluded/` on the lab host.

## Boundary (locked — Phase 6 ambient)

```
Real ESP32-S3 RF (ambient host LE ADV) → BLE Advertising Access Address = FACT
Real ESP32-S3 RF (ambient host LE ADV) → CRC-valid BLE 1M packet         = not proven
First observed limit                               = after AA (G/F)
Coarse post-AA timing/CFO alone                    = insufficient (6B FACT)
```

## Phase 12 addendum (controlled TX — do not erase above)

Controlled `.89` Raw-IQ BLE 1M GFSK TX → `.88` CAP16 **does** recover AA → PDU → CRC → payload  
(`C-PHY-015`/`016`/`018`/`019` FACT). Details: [`PHASE12-CONTROLLED-E2E.md`](PHASE12-CONTROLLED-E2E.md).  
This is a **different RF source class** than the ambient advertising experiments above.

## Next (gated — needs new brief)

Ambient CRC still open. Controlled E2E closed in Phase 12. Optional: CAP20 / matched filter for ambient — still no greenfield PHY unless gap is FACT.
