# PHASE12 — Controlled BLE 1M GFSK E2E (A-2026-122 addendum)

**Date:** 2026-11-29  
**Cross-lab:** ESP32.esp-iq Phase 12 (`docs/PHASE12-BLE-1M-GFSK-E2E.md`)  
**TX campaign:** A-2026-123 (`C-TX-017`)  
**Verdict:** **CRC-VALID PASS** on controlled Raw-IQ TX → CAP16 (not ambient advertising)

## Provenance rule

| Era | RF source | AA | PDU/CRC |
|-----|-----------|----|---------|
| Phase 6 / 6B (this audit) | Host `hci0` LE advertising | **FACT** | **not proven** (`C-PHY-017`) |
| Phase 12 (esp-iq + this addendum) | `.89` research/iq-tx GFSK IQ10 + NCO-clear | **FACT** | **FACT** (`C-PHY-015`/`016`/`018`/`019`) |

**Do not delete or rewrite Phase-6 claims.** Ambient advertising CRC remains unproven. Phase 12 is a new evidence class.

## Chain

```text
known ADV_IND (A-122 ble_packet)
 → GFSK IQ (A-122 gfsk_mod) → IQ10
 → .89 PLAY/HOLD + NCO-clear (A-123 path)
 → RF → .88 CAP16 16380 @ 16 MS/s
 → Fallback-D demod (+ sample-phase/CFO search)
 → AA 0x8E89BED6 → PDU → CRC → payload
```

Offline Gate 12A reuses Phase-5 tools; RF evidence lives under  
`/home/martin/projects/esp-iq/docs/evidence/phase12/e2e_20261129T230057Z/`.

## Claims touched

| ID | New status | Note |
|----|------------|------|
| C-PHY-015 | **FACT** (scoped) | Controlled TX CRC; ambient Phase-6 still failed |
| C-PHY-016 | **FACT** (scoped) | Payload match vs TX ground truth |
| C-PHY-017 | FACT (unchanged) | Ambient sweep still no CRC |
| C-PHY-018 | **FACT** | Full controlled E2E statement |
| C-PHY-019 | **FACT** | ≥2 payloads |

## Evidence IDs

- `EVID-PHY-P12-OFFLINE` — Gate 12A  
- `EVID-PHY-P12-E2E` — RF E2E PASS folder above
