# Audit Campaign: ESP32-S3 TX PHY & Raw-I/Q Playback

```yaml
id: esp32-s3-tx-phy-2026-11
audit_id: A-2026-123
project_id: esp32-sdr-trx
started: 2026-11-29
ended: null
status: active
profile: lab-tool
environment: lab
standard_version: "0.7.2"
standard_gaps: []
technologies:
  - esp32-polar-phy-tx
  - esp32-wifi-tone-tx
  - esp32-undoc-iq-rx
  - esp32-apll-fm-tx
related_audits:
  - esp32-raw-iq-modem-capture-2026-11
  - esp32-raw-iq-ble-phy-2026-11
  - esp32-iq-capture-2026-11
  - esp32-sdr-trx-2026-foreign
  - esp32sdr-2026-foreign
upstream_pins:
  jochenhammes/esp32-sdr-trx:
    main: "e1aebbf2ef508c7199a9b6c6c277b57fe0b51aa9"
    research/iq-tx: "6de35a5138c8f6d7bf6af2b6c8dd0c99342e72f0"
  lozaning/ESP32SDR: "dbff7bb"
  mb6611/esp32-d8tx: "d435ae3"
  Falconier/ESPtransceiver: "44368bb"
  whstudio123/esp32-iq-tx: "cf88cb6"
reuse_outcomes:
  reused:
    - esp32-polar-phy-tx
    - esp32-wifi-tone-tx
    - esp32-undoc-iq-rx
    - methods/hw-path-gate.md
    - methods/esp32-modem-dump-capture.md
  new: []
  not_helped: []
  process: >
    Independent TX-side campaign. Prior Raw-I/Q-DAC-TX REJECTED
    (ESP32SDR path) must not be silently kept or silently lifted.
    esp32-sdr-trx research/iq-tx creates a documented CONFLICT.
  decisions_touched:
    - tx-contracts-tx001-tx008
    - playback-claims-a-through-j-separated
    - polar-and-tone-before-raw-iq
    - reject-vs-supersede-requires-own-lab
```

## Ziel

**Leitfrage:** Welche RF-TX-Mechanismen sind auf dem ESP32-S3 tatsächlich vorhanden, welche können wir im eigenen Labor reproduzieren, und ist insbesondere der von jochenhammes/`esp32-sdr-trx` (research/`iq-tx`) beschriebene Raw-I/Q-Playback-Engine ein **real nutzbarer** TX-Pfad?

**Kern-Konflikt:**

| Quelle | Aussage | Epistemik bisher |
|--------|---------|------------------|
| A-2026-043 / `esp32-wifi-tone-tx` | DAC-Replay auf S3 strahlt keine I/Q (`EVID-TONE-2026-10-12-003`) | `REJECTED` (Upstream-Lab → KB) |
| `esp32-sdr-trx` `research/iq-tx` + `esp32-iq-tx` | SRAM→`dactrig`/`0x60033D64` Playback @ 40/80 Msps erreicht RF (nach NCO-Disable) | Upstream author-reported — **nicht** unser `MEASURED` |

Die alte REJECTED-Aussage darf weder ungeprüft beibehalten noch wegen README automatisch aufgehoben werden. Korrektur nur als `SUPERSEDED`/`REVISED` mit eigener Evidence (`C-TX-012`, Ende).

## Abgrenzung

| | A-2026-121 | A-2026-122 | **A-2026-123** |
|--|------------|------------|----------------|
| Frage | RF → Raw I/Q RX | Raw I/Q → BLE PHY | **TX-Contracts + Playback-Konflikt** |
| Board | `.88` CAP/SPEC | `.88` CAP→AA | `.88` TX (+ RX-Verify) |
| Out | TX implementieren | Wi‑Fi OFDM | Freiraum-TX ohne Lab-Dämpfung |

## Scope

| In | Out |
|----|-----|
| TX-Contracts TX-001…008 | Legal/EIRP als Claim aus Code |
| Code-Forensik: sdr-trx / iq-tx / d8tx / ESPtransceiver / ESP32SDR | GNU Radio / externer DAC / FPGA als Flucht |
| Polar TX Lab auf `.88` vor Raw-I/Q | Antenne ohne Dämpfung / unlizenzierte Freiraumabstrahlung |
| Wi‑Fi Tone TX Lab | Continuous 80 Msps Host-Stream als Default-Annahme |
| Minimal IQ tests (DC/tone/conj) vor BLE | BLE-TX bevor Playback RF bewiesen |
| A–J Playback-Claims getrennt | Chip-Transfer S3↔Classic ohne Registerbeleg |

## Exit-Kriterien

| # | Kriterium | Status |
|---|-----------|--------|
| 1 | TX-Contract-Raster TX-001…008 + A–M Zerlegung | **done** |
| 2 | SOURCE-MATRIX + Desk-Pins | **done** |
| 3 | Phase-1 Deep Forensics + Method-Matrix | **done** (`PHASE1-FORENSICS.md`) |
| 4 | Lab-Gate Polar TX `.88` → unabhängiger RX | offen |
| 5 | Lab-Gate Wi‑Fi Tone TX `.88` | offen |
| 6 | Optional S3-TX → S3-RX CAP16/SPEC Loop | offen |
| 7 | Minimal Raw-I/Q Playback RF (`LAB-IQ-MINIMAL.md`) | offen |
| 8 | Rate ladder + seam/streaming Klassifikation | Desk seed; Lab offen |
| 9 | Nur bei Playback-PASS: GFSK/BLE E2E | bewusst gated |
| 10 | `C-TX-012` entscheiden (keep / SUPERSEDED) | Ende |
| 11 | TX-Level 1…6 + `RAW-IQ-TX-STATUS.md` | Desk decision; Lab offen |
| 12 | `ta-assist index` + `check` | nach Phase 1 |

## Decision Trace

| Entscheidung | Benötigte Frage | Evidence-ID | Konsequenz | Wissenszeitpunkt |
|--------------|-----------------|-------------|------------|------------------|
| Polar+Tone vor Raw-I/Q | Haben wir mindestens einen selbst gemessenen S3-TX-Carrier? | Lab pending | Kein Playback-Lab vor Level-1/2 | KNOWN BEFORE TEST |
| A–J nicht ableiten | Beweist Tone RF arbitrary I/Q? | — | Nein — Claims getrennt | KNOWN BEFORE TEST |
| Prior REJECTED bleibt bis Lab | Widerlegt research/iq-tx die ESP32SDR-Falsifikation? | CONFLICT | `C-TX-012` erst am Ende | KNOWN BEFORE TEST |
| `.88` DUT | Gleiches Board wie A-121/122 RX? | `EVID-IQ-LAB-S3-ID` | TX auf bekanntem S3; FW aktuell esp-sdr | DISCOVERED DURING TEST (FW überschrieben) |

## Kill-Kriterien

**Hypothese H-TX:** Auf Lab-ESP32-S3 `.88` existiert ein programmierbarer Raw-I/Q-Playback-Pfad, der gespeicherte Samples als RF-Seitenbänder nachweisbar macht.

| # | Kill / Widerlegt wenn | Status |
|---|----------------------|--------|
| 1 | Polar- und Tone-Gate PASS, aber kein IQ-Test (DC/tone/conj) erzeugt erwartetes RF-Merkmal bei korrektem NCO-Disable + Bank-Grant (3 unabhängige Versuche) | offen |
| 2 | Register/`dactrig` läuft (done-bit), On-Chip-Sensor reagiert, aber unabhängiger RX sieht nie Seitenband oberhalb Noise — und Varianten (filter, bit18, banks) erschöpft → Contract ≠ RF-Playback | offen |
| 3 | Nur Burst ≤204.8 µs nachweisbar, Continuous/Streaming scheitert reproduzierbar → Fall C dokumentieren, nicht als Full-IQ-TX verkaufen | kein Kill; Klassifikation |

## Genutzte Methoden

| Method | Pfad |
|--------|------|
| Hardware-Path Gate | [`methods/hw-path-gate.md`](../../methods/hw-path-gate.md) |
| Modem Dump Capture (RX verify) | [`methods/esp32-modem-dump-capture.md`](../../methods/esp32-modem-dump-capture.md) |

## Artefakte

| File | Role |
|------|------|
| [`claims.yaml`](claims.yaml) | `C-TX-001`…`C-TX-012` |
| [`evidence.md`](evidence.md) | Evidence IDs + prior cross-refs |
| [`SOURCE-MATRIX.md`](SOURCE-MATRIX.md) | Upstream pins / epistemic |
| [`TX-CONTRACTS.md`](TX-CONTRACTS.md) | TX-001…008 |
| [`PLAYBACK-CLAIMS.md`](PLAYBACK-CLAIMS.md) | A–J Zerlegung |
| [`TX-METHOD-MATRIX.md`](TX-METHOD-MATRIX.md) | Phase-1 Projektmatrix |
| [`LAB-GATES.md`](LAB-GATES.md) | Polar / Tone / IQ / Loopback gates |
| [`TX-LEVELS.md`](TX-LEVELS.md) | Level 1…6 Scorecard |
| [`PHASE1-FORENSICS.md`](PHASE1-FORENSICS.md) | Deep register/sequence forensics |
| [`A121-CONFLICT.md`](A121-CONFLICT.md) | Prior DAC REJECTED vs candidate path |
| [`LAB-IQ-MINIMAL.md`](LAB-IQ-MINIMAL.md) | IQ-01…05 Lab plan (no BLE) |
| [`RAW-IQ-TX-STATUS.md`](RAW-IQ-TX-STATUS.md) | Compact Phase-1 decision |
| `desk/` | Shallow clones (lokal, nicht SoT) |

## Recht / Lab

2.4 GHz / 13 cm TX nur unter abgeschirmter / gedämpfter / leitungsgebundener Lab-Bedingung. Rechtliche Zulässigkeit ist **kein** technischer Claim und wird nicht aus Code abgeleitet.

## Cross-campaign note (2026-11-29, A-2026-125 Phase 6)

No second ESP32-S3 was available for Polar/Tone/Raw-IQ TX flash. `.88` stayed on esp-iq RX.  
External classic-ESP32 SoftAP → `.88` CAP16/IQTX showed ON/OFF RMS correlation (`EVID-TX-2026-11-29-RXREADY`).  
**C-TX-001 / C-TX-002 / C-TX-005 remain HYPOTHESIS.** SoftAP evidence must not be read as S3 TX FACT. C-TX-012 unchanged.

## Bezug SoT

- A-2026-121 [`esp32-raw-iq-modem-capture-2026-11`](../esp32-raw-iq-modem-capture-2026-11/) — RX CAP16/SPEC `.88`
- A-2026-122 [`esp32-raw-iq-ble-phy-2026-11`](../esp32-raw-iq-ble-phy-2026-11/) — PHY/Normalizer (später TX-Vektor)
- A-2026-125 [`esp32-esp-iq-2026-11`](../esp32-esp-iq-2026-11/) — esp-iq RX/IQTX + Phase-6 SoftAP loopback
- Sheets: [`esp32-polar-phy-tx`](../../technologies/esp32-polar-phy-tx/SHEET.md), [`esp32-wifi-tone-tx`](../../technologies/esp32-wifi-tone-tx/SHEET.md), [`esp32-undoc-iq-rx`](../../technologies/esp32-undoc-iq-rx/SHEET.md)
- Foreign: [`esp32-sdr-trx-2026-foreign`](../esp32-sdr-trx-2026-foreign/), [`esp32sdr-2026-foreign`](../esp32sdr-2026-foreign/)
