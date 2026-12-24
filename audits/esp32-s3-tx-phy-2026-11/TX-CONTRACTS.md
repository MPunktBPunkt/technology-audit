# TX-Contract-Raster

```yaml
audit: esp32-s3-tx-phy-2026-11
rule: Never mix contracts in one claim. S3 ≠ Classic without register proof.
```

| Contract | Beschreibung | Ausgangsstatus | Sheet / Audit |
|----------|--------------|----------------|---------------|
| **TX-001** | ESPARGOS public Raw-I/Q TX | `UNKNOWN` / WITHHELD | `esp32-undoc-iq-rx`; EVID-IQ TXA RX-only public |
| **TX-002** | Polar PHY TX (freq + gain records) | Upstream `FACT`; **eigene Lab offen** | `esp32-polar-phy-tx` |
| **TX-003** | Wi‑Fi Tone TX (CW / channel-grid) | Upstream `FACT`; **eigene Lab offen** | `esp32-wifi-tone-tx` |
| **TX-004** | Raw-I/Q Playback Engine (`dactrig` / SRAM) | **Code FACT** (`C-TX-004`); **RF = HYPOTHESIS/CONFLICT** (`C-TX-005`) | research/iq-tx · esp32-iq-tx vs ESP32SDR bring-up (`A121-CONFLICT.md`) |
| **TX-005** | 39 kHz Testtone → 2-FSK | `UNKNOWN` | esp32-d8tx (Classic scope first) |
| **TX-006** | esp32-iq-tx non-continuous / preloaded IQ | `UNKNOWN` | whstudio123/esp32-iq-tx |
| **TX-007** | Classic APLL/I2S FM TX | `FACT` Classic; **nicht S3** | `esp32-apll-fm-tx` |
| **TX-008** | S3 arbitrary-I/Q RF playback (usable) | `UNKNOWN` | Zielkontrakt = A∧D∧E∧F∧G∧H (siehe PLAYBACK-CLAIMS) |

## Konflikt TX-004 / RF (Kern) — Phase-1 Update

```text
TX-004 mechanism existence:  FACT (code) — separate dactrig path
RF success (C-TX-005):       HYPOTHESIS — arbitrary-IQ RF still unproven on our Lab

ESP32SDR desk:     DAC configured → done-bit → no RF I/Q     → KB REJECTED (that path)
ESP32SDR Phase-8:  TXDMA + prepare_tx → PA CW seen on .88; IQ tone peak absent → PARTIAL (PA only)
research/iq-tx:    dactrig + clear NCO bit18 → RF sidebands  → author INFERENCE (not our MEASURED)
esp32-iq-tx:       same family + 3× NCO clear + HW loop claim → related
```

**Audit-Haltung:** Mechanismus ≠ automatisch RF. Phase-8 (ESP32.esp-iq `docs/PHASE8-RAW-IQ-TX-LOOPBACK.md`) bestätigt: Buffer/Play/PA ≠ Raw-IQ Spektralkontrolle. A-043 Negativ **behalten**. `C-TX-012` erst nach eigenem Lab.

## Methodentypen (Auflösung „TX“)

| Typ | Beispiel-Contract |
|-----|-------------------|
| Polar modulation | TX-002 |
| Tone modulation / CW keying | TX-003 |
| FSK via tones | TX-003, TX-005 |
| Raw I/Q playback | TX-004, TX-006, TX-008 |
| DAC playback (register engine) | TX-004 (may ≠ RF) |
| PHY calibration carrier | TX-003 prep / NCO |

## Chip-Scope Gate

Für jede Implementierung dokumentieren: Chip, Rev, PHY/IDF, Register, SRAM-Adresse, Clock.  
`ESP32 funktioniert → S3 funktioniert` ohne Beleg = `REJECTED` Transfer.
