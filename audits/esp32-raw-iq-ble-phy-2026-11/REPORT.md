# REPORT — A-2026-122 (rolling)

## Status

**active** — Phase 6 real RF **partial** (AA FACT, CRC not yet). STOP — no architecture change.

## Verdict so far (Leitfrage)

Synthetic path FACT. Real CAP16@16 MS/s through Phase-5 pipeline reaches **ADV AA**; **CRC-valid PDU not achieved** (failure **G/F**). `C-PHY-013`/`014` FACT; `C-PHY-015` still HYPOTHESIS.

## current (manual snapshot; retrieval regenerates)

| Field | Value |
|-------|-------|
| status | active / Phase-6 AA without CRC |
| open_points | Real CRC-valid PDU; HCI correlation; CAP20/SNR/timing without new PHY |
| next_evidence | Minimal SNR/timing improvements on same pipeline — not GR port |
| rejected_highlights | Phase-6 CRC-PASS; libbtbb-as-IQ-demod; IQS-for-BLE-1M |

## Phase checklist

| Phase | Result |
|-------|--------|
| 0–4 | done |
| 5 Synthetic | **PASS** — [`SYNTHETIC-BLE-RESULT.md`](SYNTHETIC-BLE-RESULT.md) |
| 6 Real BLE | **NO CRC PASS** — [`REAL-RF-RESULT.md`](REAL-RF-RESULT.md); AA FACT |
| 7 Correlation | gated on CRC |
| 8 PoC CRC×3 | not started |

## Architecture (working target)

```
ESP32-S3 .88 ──ESP-SDR CAP──► Raw I/Q ──Normalizer──► BLE 1M decoder
                                                         │
                                              ┌──────────┴──────────┐
                                              ▼                     ▼
                                         RF Evidence          BT Analyzer
                                              └──────────┬──────────┘
                                                         ▼
                                                   Correlation
```

Subject to change if landscape finds a better consumer than gr-bluetooth.

## Claims

See [`claims.yaml`](claims.yaml): `C-PHY-008`…`014` **FACT** (thru AA); `C-PHY-015`/`004` HYPOTHESIS; `C-PHY-016`/`005` UNKNOWN.
