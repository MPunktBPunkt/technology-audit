# REPORT — A-2026-122 (rolling)

## Status

**active** — Phase 6/6B ambient boundary preserved; **Phase 12 controlled E2E CRC PASS**.

## Verdict so far (Leitfrage)

**Two RF classes:** (1) Ambient host LE advertising → AA FACT, CRC not proven (`C-PHY-017`). (2) Controlled `.89` Raw-IQ GFSK TX → `.88` CAP16 → AA+PDU+CRC+payload **FACT** (`C-PHY-015`/`016`/`018`/`019`). See [`PHASE12-CONTROLLED-E2E.md`](PHASE12-CONTROLLED-E2E.md).

## current (manual snapshot; retrieval regenerates)

| Field | Value |
|-------|-------|
| status | active / controlled E2E PASS; ambient CRC still open |
| open_points | Ambient advertising CRC; absolute Hz/dBm; phone interoperability |
| next_evidence | Optional ambient revisit; no HCI/GATT required for PHY lab claim |
| rejected_highlights | CRC via coarse sync alone on Phase-6 grid; equating Phase 12 with phone BLE |

## Phase checklist

| Phase | Result |
|-------|--------|
| 0–4 | done |
| 5 Synthetic | **PASS** — [`SYNTHETIC-BLE-RESULT.md`](SYNTHETIC-BLE-RESULT.md) |
| 6 Real BLE | **NO CRC PASS** (ambient) — [`REAL-RF-RESULT.md`](REAL-RF-RESULT.md); AA FACT |
| 6B Post-AA | **done** — [`PHASE6B-POST-AA.md`](PHASE6B-POST-AA.md); no CRC; sync-grid REJECTED |
| 12 Controlled E2E | **PASS** — [`PHASE12-CONTROLLED-E2E.md`](PHASE12-CONTROLLED-E2E.md); CRC FACT |
| 7 Correlation | partially unblocked for controlled TX; ambient still gated |
| 8 PoC CRC×3 | controlled TX already multi-capture; ambient not started |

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

See [`claims.yaml`](claims.yaml): `C-PHY-008`…`019` as documented; ambient `C-PHY-017` FACT; controlled `C-PHY-015`/`016`/`018`/`019` FACT (Phase 12).
