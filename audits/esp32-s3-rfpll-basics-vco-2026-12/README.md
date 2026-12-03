# A-2026-136 — ESP32-S3 RFPLL basics, fractional-N, and VCO

```yaml
id: esp32-s3-rfpll-basics-vco-2026-12
audit_id: A-2026-136
title: ESP32-S3 RFPLL basics, fractional-N, sigma-delta, and VCO
project_id: esp32-esp-iq
started: 2026-12-03
ended: 2026-12-03
status: closed
profile: lab-tool
environment: desk
standard_version: "0.7.2"
product_repo: ESP32.esp-iq
technologies:
  - esp32-undoc-iq-rx
related_audits:
  - esp32-s3-rfpll-source-forensics-2026-12
  - esp32-slzb-802154-iq-capture-2026-12
note: >
  Desk classification only. No firmware change, no new capture,
  no re-scoring of Zigbee evidence. Extends A-2026-135; does not
  replace its source matrix or its silicon register record.
```

Which blocks of a fractional-N RFPLL the ESP32-S3 receive path actually forces us to keep, and which of those blocks are official, reverse-engineered, observed, or still unknown.

The classification is in [REPORT.md](REPORT.md). Pins are in [SOURCES.md](SOURCES.md). Claim graph: [claims.yaml](claims.yaml). Pointers: [evidence.md](evidence.md).

## Ziel

Give the ongoing `set_chanfreq` / `set_rf_freq_offset` work a PLL vocabulary that does not promote a textbook fractional-N story, or an eSpDR formula, into an Espressif fact.

## Scope

- Im Scope: PLL block diagram as it applies to S3 RX; official digital PLL versus the 2.4 GHz clock generator; reference-frequency path; the observed word `W`; sigma-delta and VCO only as far as a source names them; 5/6 mode; register fields already read or written; where `set_chanfreq` and `set_rf_freq_offset` sit.
- Nicht im Scope: implementing `FREQ_OFF`; changing `CAP16` or `set_chanfreq`; new firmware; new RF experiments; re-opening A-2026-134 Zigbee conclusions; disassembly beyond what A-2026-135 and the product pll-probe report already recorded.

## Exit-Kriterien

| # | Kriterium | Status |
|---|-----------|--------|
| 1 | Digital/system PLL and the 2.4 GHz clock generator are separate sections, with official citations | met |
| 2 | eSpDR `W` formulas are sourced and not labeled as an Espressif specification | met |
| 3 | Every register row in the map has a status; unnamed fields stay UNKNOWN | met |
| 4 | `0x62:7` and `0x62:12` are not called a lock bit | met |
| 5 | `0x67:4/5 = 0x20` stays a raw byte, not a hertz bandwidth | met |
| 6 | `2405` and `2412` sharing `W` is stated as the observed fact, with the channel-map cause classified apart | met |
| 7 | No product code changed | met |

## Decision Trace

| Entscheidung | Benötigte Frage | Evidence-ID | Konsequenz | Wissenszeitpunkt (opt.) |
|--------------|-----------------|-------------|------------|-------------------------|
| No `FREQ_OFF`, no CAP16 edit, no new tune API | Does the PLL model justify a firmware change? | `EVID-RFPLL-A135` | Nein. The open items are reference division, VCO hertz, the kept capacitor code, and absolute hertz. | KNOWN BEFORE TEST |

## Engineering Review Checks

No target code is changed. The check is the non-change.

| Evidence-ID | Review Check | Wissenszeitpunkt (opt.) |
|-------------|--------------|-------------------------|
| `EVID-RFPLL-DS` | Do not treat datasheet "dividers" and "calibration" as permission to name `0x62` or `0x63` in firmware comments as official fields. | KNOWN BEFORE TEST |
| `EVID-RFPLL-BASE` | Do not branch a new tune path on `0x67 == 0x20` meaning a bandwidth in hertz. | KNOWN BEFORE TEST |

## Kill-Kriterien

```text
NO JUSTIFIED KILL CRITERION
Begründung: This campaign registers no new lab hypothesis and runs no capture.
C-S3PLL-010 (A-2026-135) stays the open bandwidth hypothesis and is not retested here.
```

## Genutzte Methoden

| Method | Pfad |
|--------|------|
| Hardware path gate | [`methods/hw-path-gate.md`](../../methods/hw-path-gate.md) |

## Bezug Inventar

- `esp32-undoc-iq-rx` — the sheet already says the dump path is not a documented Espressif SDR API. This audit does not add register names to that sheet.

## Ergebnisse

- [REPORT.md](REPORT.md)
- Prior source and silicon record: [`../esp32-s3-rfpll-source-forensics-2026-12/REPORT.md`](../esp32-s3-rfpll-source-forensics-2026-12/REPORT.md)
- Product register rows: `ESP32.esp-iq` `docs/evidence/phase18-a134-slzb-iq/freq-baseline/REPORT.md` and `pll-probe/REPORT.md`

## Knowledge Feedback

| Lab/Field | Neue Evidence-ID | Zurück in |
|-----------|------------------|-----------|
| none (desk classification of existing records) | `EVID-RFPLL-TRM`, `EVID-RFPLL-DS`, `EVID-RFPLL-HDG`, `EVID-RFPLL-IDF` | not copied into the technology sheet; official text does not name the RFPLL registers |

Desk-Evidence ≠ Lab-Fact ≠ Field-Fact.

## Lessons → Transfer

- A digital BBPLL fact (block `0x66`, 320/480 MHz) must not be reused as the 2.4 GHz LO law.
- A fractional-N textbook block must not be reused as a bit name on `0x63`.
