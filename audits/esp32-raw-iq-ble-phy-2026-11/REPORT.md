# REPORT — A-2026-122 (rolling)

## Status

**active** — Phase 6 + **6B** complete: AA FACT; CRC not proven; coarse sync-only REJECTED.

## Verdict so far (Leitfrage)

Boundary locked: real S3 RF → ADV AA is FACT; CRC-valid packet is not. Phase 6B shows broad post-AA timing/CFO/whitening sweeps do **not** yield CRC (`C-PHY-017`). Next needs explicit brief — not more blind RF, not gr-bluetooth.

## current (manual snapshot; retrieval regenerates)

| Field | Value |
|-------|-------|
| status | active / boundary post-AA |
| open_points | Representation/SNR vs deeper sync; CRC-valid real PDU; HCI correlation |
| next_evidence | Explicit brief only (e.g. CAP20 / matched filter) |
| rejected_highlights | CRC via coarse sync alone; Phase-6 CRC-PASS; IQS-for-BLE-1M |

## Phase checklist

| Phase | Result |
|-------|--------|
| 0–4 | done |
| 5 Synthetic | **PASS** — [`SYNTHETIC-BLE-RESULT.md`](SYNTHETIC-BLE-RESULT.md) |
| 6 Real BLE | **NO CRC PASS** — [`REAL-RF-RESULT.md`](REAL-RF-RESULT.md); AA FACT |
| 6B Post-AA | **done** — [`PHASE6B-POST-AA.md`](PHASE6B-POST-AA.md); no CRC; sync-grid REJECTED |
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

See [`claims.yaml`](claims.yaml): `C-PHY-008`…`014`/`017` **FACT**; `C-PHY-015`/`004` HYPOTHESIS; `C-PHY-016`/`005` UNKNOWN.
