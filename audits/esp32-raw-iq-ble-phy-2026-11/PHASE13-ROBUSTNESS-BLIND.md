# Phase 13 addendum (A-2026-122)

Cross-repo note for ESP32.esp-iq Phase 13.

Primary report: `ESP32.esp-iq/docs/PHASE13-BLE-ROBUSTNESS-AND-BLIND-AMBIENT.md`  
Evidence: `ESP32.esp-iq/docs/evidence/phase13/`  
Verdict: **PARTIAL_TRACK_A_PASS** (controlled robustness + blind param search FACT; unknown ambient FINAL OPEN)

## Claim updates

| Claim | Status | Note |
|-------|--------|------|
| C-PHY-017 | FACT (reinforced) | Phase-13L revisit still 0 CRC on Phase-6 AA raws |
| C-PHY-020 | **FACT** | Independent whitening+CRCInit UNIQUE on controlled CAP16 |
| C-PHY-021 | **FACT** | HOLD/CAP class rates (empty ≠ TX fail) |
| C-PHY-022 | **HYPOTHESIS** | Unknown ambient full CRC — not met this session |

Do not rewrite Phase-6 ambient historical claims as CRC-valid.
