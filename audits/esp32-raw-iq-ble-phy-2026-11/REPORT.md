# REPORT — A-2026-122 (rolling)

## Status

**active** — Phase 5 synthetic **PASS**. Stop before real RF (Phase 6 gated).

## Verdict so far (Leitfrage)

**Written:** Normalizer (**B**) + minimal GFSK demod (**D**). **gr-bluetooth (C) blocked** (no GNU Radio / archived) — class **H**. **E** still not justified. Synthetic CRC-valid ADV_IND end-to-end (`C-PHY-008`…`012` = FACT). Real S3 RF still open (`C-PHY-004`).

## current (manual snapshot; retrieval regenerates)

| Field | Value |
|-------|-------|
| status | active / Phase-5 synthetic PASS |
| open_points | Real longer CAP @ 16 MS/s; HCI correlation; optional GR port |
| next_evidence | Controlled BLE advertiser + S3 CAP (Phase 6) — only after this STOP review |
| rejected_highlights | libbtbb-as-IQ-demod; SoapyESPSDR-for-S3-CAP; IQS-for-BLE-1M; gr-bluetooth-runnable-here |

## Phase checklist

| Phase | Result |
|-------|--------|
| 0 Structure | done |
| 1 Landscape | done |
| 2 Compatibility | done |
| 3 IQ char | done |
| 4 Normalizer | design + **implemented** in lab tools |
| 5 Synthetic | **PASS** — [`SYNTHETIC-BLE-RESULT.md`](SYNTHETIC-BLE-RESULT.md) |
| 6 Real BLE | **stopped / not started** |
| 7 Correlation | not started |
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

See [`claims.yaml`](claims.yaml): `C-PHY-008`…`012` **FACT** (synthetic); `C-PHY-004`/`005` still HYPOTHESIS (real RF); `C-PHY-001`…`003` INFERENCE.
