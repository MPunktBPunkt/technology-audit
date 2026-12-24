# Evidence — A-2026-123 (ESP32-S3 TX PHY)

```yaml
audit_id: A-2026-123
updated: 2026-11-29
```

## Prior cross-refs (not new FACTS of this campaign)

| ID | Claim (Kurz) | Status | Quelle |
|----|--------------|--------|--------|
| `EVID-IQ-LAB-S3-ID` | Board `.88` = ESP32-S3 MAC `68:b6:b3:29:33:9c` | MEASURED | A-2026-121 |
| `EVID-IQ-LAB-S3-FW` | Flashed esp-sdr@3ab3b65 on `.88` (RX campaign) | MEASURED | A-2026-121 — **TX-FW currently overwritten** |
| `EVID-IQ-LAB-S3-CAP` / `C-IQ-008` | CAP16 RX PASS on `.88` | FACT | A-2026-121 |
| `EVID-IQ-LAB-S3-SPEC-USB` / `C-IQ-011` | On-chip SPEC PASS | FACT | A-2026-121 |
| `EVID-PHY-SYNTH-VECTOR` | BLE 1M synthetic IQ vector | FACT | A-2026-122 |
| `EVID-TONE-2026-10-12-003` | ESP32SDR DAC replay completes, no commanded RF on S3 | FACT (upstream desk) | A-2026-043 — **Konfliktpartner** |
| `EVID-POLAR-2026-10-11-001` | Polar TX protocol + LO in code | FACT (desk) | A-2026-030 |
| `EVID-POLAR-2026-10-11-003` | Release-TX = polar; raw I/Q on research only | FACT (desk) | A-2026-030 |

## Desk — this campaign (Phase 0 + Phase 1 deep)

| ID | Claim (Kurz) | Status | Quelle |
|----|--------------|--------|--------|
| `EVID-TX-2026-11-29-PIN` | Upstream shallow pins recorded | FACT | README pins |
| `EVID-TX-2026-11-29-CONFLICT` | Two incompatible upstream narratives on S3 DAC/I/Q TX RF | FACT (meta) | ESP32SDR vs IQ-TX-PHASE-A / esp32-iq-tx; `A121-CONFLICT.md` |
| `EVID-TX-2026-11-29-DACREG` | `IQ_DAC_REG/PLAY 0x60033D64`; bank2 `0x3FCD0000`; 16384 words; rate bit15 | FACT (code) | `iqtest.h`; `esp32s3.c` @ pins |
| `EVID-TX-2026-11-29-PACK` | Word = complex sample: I10[9:0], Q10[19:10] | FACT (code) | `radio.c` `iq_fill`; `iq_tx_pack` |
| `EVID-TX-2026-11-29-SEQ` | Sequence: fill→key→grant4→NCO clear→PLAY run/poll done | FACT (code) | `radio_iq_op` / `iq_play`; `iq_backend_start` |
| `EVID-TX-2026-11-29-NCOBIT` | Clear bit18 @ `0x60006040` (iq-tx also 044/04c) after tone prep for IQ RF | **FACT** (Lab Phase 9) | was INFERENCE; elevated by `EVID-TX-2026-11-29-NCO-IQ-PASS` |
| `EVID-TX-2026-11-29-RATE` | bit15 + `rom_dac_rate_set` select 40/80 Msps; author offset halves | INFERENCE | Stage6; esp32s3.c; Phase-A table |
| `EVID-TX-2026-11-29-BURST` | Max one shot ≤16384 complex; ~204.8 µs @80 Msps; MCU re-trigger seam | INFERENCE | Stage6; `iq_play`; DESIGN-IQ-TX |
| `EVID-TX-2026-11-29-STREAMFAIL` | CPU/GDMA refill while playing corrupts bank2 words (E1/E2) | INFERENCE (upstream lab) | DESIGN-IQ-TX.md — not our MEASURED |
| `EVID-TX-2026-11-29-BIT19` | bit19 semantics CONFLICT: hold (sdr-trx Stage6) vs loop (esp32-iq-tx) | FACT (meta conflict) | Stage6 table vs `esp32s3.c` `BIT(19)` |
| `EVID-TX-2026-11-29-D8CHIP` | d8tx = Classic + 39 kHz tones — not S3 IQ | FACT | desk/esp32-d8tx README |
| `EVID-TX-2026-11-29-28P6` | ESPtransceiver 28.6 Hz + gain — polar-class | FACT | desk/ESPtransceiver |
| `EVID-TX-2026-11-29-IQTX-SAME` | esp32-iq-tx = same dactrig/SRAM family as research/iq-tx | FACT (code) | REGISTERS.md + esp32s3.c parity |

## Lab — MEASURED (Phase 2+)

| ID | Claim | Status | Artefakt |
|----|-------|--------|----------|
| *(pending)* | Polar TX on `.88` | — | `lab/` |
| *(pending)* | Tone TX on `.88` | — | `lab/` |
| *(pending)* | Minimal IQ playback RF | — | `lab/` |
| `EVID-TX-2026-11-29-NOS3TX` | *(historical)* initially no 2nd S3; superseded by `.89` inventory | SUPERSEDED | Phase 6/7/8 |
| `EVID-TX-2026-11-29-RXREADY` | Independent `.88` CAP16 RX correlates with SoftAP + TXTONE RF | FACT (RX path) | phase6/phase7 evidence |
| `EVID-TX-2026-11-29-TXTONE` | `.89` ESP32SDR TXTONE → `.88` CAP16 CW peak lock + relative BB mapping | FACT | `ESP32.esp-iq` Phase 7 |
| `EVID-TX-2026-11-29-RAWIQ-PARTIAL` | `.89` `TXLOAD`/`TXDMA` accepts IQ + radiates PA CW; **no** digital IQ BB peak on `.88` | FACT (PARTIAL chain) | `ESP32.esp-iq` Phase 8 `docs/evidence/phase8/` — ESP32SDR path only |
| `EVID-TX-2026-11-29-NCO-IQ-PASS` | `.89` esp32-iq-tx NCO-clear + IQ10 tones → `.88` CAP16 peaks track f0/±Δf; NCO-OFF = carrier-like | FACT | `ESP32.esp-iq` Phase 9 `docs/evidence/phase9/` — elevates C-TX-005 (scoped) |
| `EVID-TX-2026-11-29-TXCHAR` | Phase-10 quantitative: freq sweep R²≈1, error σ~5 kHz; repeat lock=1.0; amp relative monotone; 30 min drift ≤1 bin | FACT | `ESP32.esp-iq` Phase 10 `docs/evidence/phase10/` |
| `EVID-TX-2026-11-29-RETRIGGER` | MCU re-HOLD same IQ10 buffer gaps 200/50/0 ms → lock_rate=1.0 IQ peaks (not continuous stream) | FACT | Phase 10 `docs/evidence/phase10/retrigger/` — elevates C-TX-009 scoped |
| `EVID-TX-2026-11-29-BOUNDARY` | IDF/FreeRTOS/MMIO/PHY boundary table for verified IQ TX path | FACT (code) | Phase 11 `docs/evidence/phase11/forensics/idf_boundary.md` |
| `EVID-TX-2026-11-29-BRINGUP` | Reset/multi-burst/NCO/IQ bring-up tests A,C–G PASS; power-cycle UNKNOWN | FACT | Phase 11 `docs/evidence/phase11/phase11_bringup_summary.json` |
| `EVID-TX-2026-11-29-BLE1M-GFSK` | BLE 1M GFSK IQ10 → `.89` Raw-IQ TX → `.88` CAP16 GFSK-like RF; E2E CRC with A-122 | FACT | ESP32.esp-iq Phase 12 `docs/evidence/phase12/`; elevates C-TX-017 |

## Widerspruchsregel (Historie)

Wenn Lab `C-TX-005`/`C-TX-007` FACT wird und den ESP32SDR-Pfad technisch unterscheidet:

1. `EVID-TONE-2026-10-12-003` behalten (historisch wahr für diesen Pfad/Stand)
2. Neuer Claim + Evidence für den `dactrig`/NCO-clear Pfad
3. Sheet-Fallstrick: Status `SUPERSEDED`/`REVISED` mit Verweis — **nicht löschen**
4. `C-TX-012` entscheiden
