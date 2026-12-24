# RAW-IQ TX STATUS — A-2026-123 Phase 1 Desk Decision

```yaml
updated: 2026-11-29
epistemic: Desk + Lab Phases 8–12 (esp-iq). Historical Phase-1 body below retained.
```

## Lab elevation (Phases 9–12) — authoritative over desk checkboxes below

| Item | Status |
|------|--------|
| Arbitrary-IQ RF burst (tones, NCO-clear) | **FACT** — C-TX-005/014 scoped (Phases 9–11) |
| Continuous new-sample stream | **not claimed** — MCU re-HOLD only (C-TX-009) |
| BLE 1M GFSK IQ → RF → CAP16 → CRC | **FACT** — C-TX-017 + A-122 C-PHY-018 (Phase 12) |
| Phone / stack / absolute Hz / dBm | **not claimed** |

## Status (check = Desk-best candidate)

```text
RAW-IQ TX STATUS

[ ] not real
[ ] DAC-only
[ ] real but non-RF
[x] real RF burst                 # upstream author INFERENCE; own Lab UNKNOWN
[x] real arbitrary-IQ RF burst    # code packing FACT + author RF INFERENCE
[ ] real continuous arbitrary-IQ RF TX   # REJECTED (host/refill); HW loop≠new samples
```

## Compact fields

| Field | Desk value |
|-------|------------|
| **CHIP** | ESP32-S3 (code); own `.88` unproven for TX |
| **MECHANISM** | Vendor `dactrig` / PLAY `0x60033D64` ← SRAM bank2 `0x3FCD0000` |
| **SAMPLE FORMAT** | 32-bit word: I10 [9:0], Q10 [19:10], two's complement |
| **BUFFER SIZE** | ≤16384 complex (sdr-trx); ≤16128 + align 256 (esp32-iq-tx) |
| **EFFECTIVE RATE** | Configured 40/80 Msps via bit15 + `rom_dac_rate_set` — **INFERENCE** until Lab |
| **MAX BURST** | 204.8 µs @ 80 Msps × 16384; 409.6 µs @ 40 Msps; iq-tx 403.2 µs @ 40×16128 |
| **RF EVIDENCE** | Author Pluto/HackRF (research/iq-tx) — **INFERENCE**; ESP32SDR negative — **other path** |
| **S3 EVIDENCE** | Code targets S3 — **FACT**; Lab `.88` — **UNKNOWN** |
| **REPRODUCIBILITY** | Upstream claims 2 boards / 2 RX; KB own — **UNKNOWN** |
| **NEXT LAB GATE** | Gate 1 Polar → Gate 2 Tone → `LAB-IQ-MINIMAL.md` (IQ-01…05). No BLE. |

## Claim snapshot

| Claim | Status | Why (1 line) |
|-------|--------|--------------|
| C-TX-004 | **FACT** (code) | Separater Playback-Pfad in iqtest/esp32-iq-tx ≠ polar/tone |
| C-TX-005 | **HYPOTHESIS** (arbitrary-IQ RF) | Phase-8 Lab: ESP32SDR `TXLOAD`/`TXDMA` accepts IQ (**FACT**) and radiates PA CW (**FACT**), but **no** digital-tone BB peak on `.88` — IQ→RF shaping not shown. NCO-clear path still untested on our HW. |
| C-TX-006 | **INFERENCE** | Code accepts arbitrary packed IQ; RF-arbitrary gated on C-TX-005 |
| C-TX-007 | **INFERENCE** | S3 code paths exist; `.88` MEASURED pending |
| C-TX-008 | **INFERENCE** | Rate bit + author offset-halving; not our MEASURED |
| C-TX-009 | **INFERENCE** re-trigger >1 burst; continuous-new **REJECTED**; bit19 **CONFLICT** | PHASE1-FORENSICS |

## Polar / Tone (unverändert getrennt)

Polar / Wi‑Fi Tone bleiben **eigene** Contracts. Kein Polar/Tone-PASS zählt als Raw-I/Q-PASS.
