# Audit Campaign: esp32-raw-iq-modem-capture-2026-11

```yaml
id: esp32-raw-iq-modem-capture-2026-11
audit_id: A-2026-121
project_id: espargos-espsdr
started: 2026-11-29
ended: null
status: active
profile: lab-tool
environment: lab
standard_version: "0.7.2"
standard_gaps: []
technologies:
  - esp32-undoc-iq-rx
  - sdr-spectrum-fft
reviewed_commit: "ESPARGOS/esp-sdr@3ab3b65"
upstream_pins:
  ESPARGOS/esp-sdr: "3ab3b65bb62f2d9427ee33c2c3b627427e729294"
  ESPARGOS/esp-web-sdr: "pending"
  ESPARGOS/SoapyESPSDR: "pending"
  h0m3us3r/eSpDR: "pending"
  Twotoz/C5VRX: "pending"
related_audits:
  - espargos-espsdr-2026-foreign
  - esp-sdr-bridge-2026-foreign
  - c5vrx-2026-foreign
  - esp32-sdr-trx-2026-foreign
reuse_outcomes:
  reused:
    - esp32-undoc-iq-rx
    - hw-path-gate
    - sdr-spectrum-fft
  new:
    - methods/esp32-modem-dump-capture.md
  not_helped: []
  process: >
    Independent verification of ESPARGOS dump-engine claims via primary
    code/docs + planned S3 lab — does NOT treat Heise or prior foreign desk
    as SoT. Upstream FACT ≠ MEASURED.
  decisions_touched:
    - dump-engine-not-cpu-jtag-debug
    - continuous-not-lossless-full-rate-iq
    - on-device-fft-vs-host-sdr-spectrum-fft
    - tx-strictly-separated-a-b-c-d
```

## Ziel

Den von ESPARGOS beschriebenen **Modem-Dump-/Capture-Pfad** (Raw-I/Q unterhalb Wi‑Fi/BT-Modem) **unabhängig** belegen: Primärquellen, Code-/Registeranalyse, Mathematik, dann eigene S3-Messungen — nicht Projektmarketing übernehmen.

**Forschungsfragen (Exit):**

1. Kann ein vorhandener ESP32-S3 über diesen Pfad zu einer **reproduzierbaren RF-Evidence-Quelle** werden (gemeinsam mit bt-analyzer / Wi‑Fi-Tools)?
2. Wie weit lässt sich die RF-Evidence-Layer ausbauen **ohne** zusätzliche SDR-Hardware?

## Abgrenzung zu A-2026-031

| | `espargos-espsdr-2026-foreign` (A-2026-031) | dieses Audit |
|--|---------------------------------------------|--------------|
| Epistemik | Desk: Upstream-Doku als `FACT` (doku) | Code-Forensik + Lab → `FACT`/`MEASURED` nur wenn reproduziert |
| Scope | Chip-Matrix / G7 Host-Muster | Dump-Engine, Register, Buffer, FFT, Continuous, S3-PoC, RF↔Protokoll-Korrelation |
| Heise | irrelevant | nur journalistischer Einstieg, **nicht** Primärquelle |

## Scope

| In | Out |
|----|-----|
| esp-sdr Code + docs + Commit-Pin | Heise/Blog als technische Quelle |
| Dump-Engine / SRAM-Owner / Lane / Ctrl-Register | CPU/JTAG/GDB als „Debug“ vermischen |
| Burst, Ring/Continuous, on-chip FFT, S3 IQS | Vollständige BT/Wi‑Fi-PHY-Dekodierung |
| Chip-Matrix Verification (Desk → Lab S3 first) | Neue Hardware kaufen vor S3-PoC |
| TX nur Kategorien A–D, getrennt | TX implementieren / fordern |
| Negative Tests | Absolute dBm-Kalibrierung als Pflicht |

## Exit-Kriterien

| # | Kriterium | Status |
|---|-----------|--------|
| 1 | Debug-Taxonomie (Dump ≠ JTAG ≠ Stack-Debug) + ESPARGOS-Bezeichung | Teil (Desk) |
| 2 | Architekturpfad mit Code-Belegen je Pfeil (soweit Desk möglich) | Teil |
| 3 | Register-Tabelle S3 (+ Referenz C3) mit epistemic Status | Teil |
| 4 | Buffer/Sample-Format/Raten mit Code + Mathematik | Teil |
| 5 | Continuous Capture / IQS Pipeline exakt (nicht „verlustfrei 80 MS/s“) | Teil |
| 6 | Quellenmatrix; Heise nicht als Primär | offen → `SOURCE-MATRIX.md` |
| 7 | S3 Lab PoC: CAP reproduzierbar (`MEASURED`); SPEC on-chip | CAP **PASS**; SPEC **blocked** (USB node) |
| 8 | ≥1 Negative Test dokumentiert | Teil — SPEC UART `ERR transport` als Transport-Negativ |
| 9 | RF↔bekanntes Protokoll-Event Korrelation (Timing) bewertet | bewusst deferred |
| 10 | Sheet `esp32-undoc-iq-rx` + Application Knowledge Feedback | Teil (nach diesem Lab) |
| 11 | Abschlussbericht Kap. 1–24 oder explizit scoped Interim | Interim + Lab scorecard |
| 12 | `ta-assist index` + `check` clean für Kampagne | nach Lab-Update |

## Decision Trace

| Entscheidung | Benötigte Frage | Evidence-ID | Konsequenz | Wissenszeitpunkt |
|--------------|-----------------|-------------|------------|------------------|
| S3 als erste Lab-Target | Haben wir S3 + native USB? | Lab inventory (pending) | PoC auf S3; andere Chips Desk | DISCOVERED DURING TEST |
| Continuous ≠ Full-rate IQ | Was sagt Code/Docs zu Coverage? | `EVID-IQ-2026-11-29-CONT` | Kein Claim „80 MS/s gapless to host“ | KNOWN BEFORE TEST |
| On-device FFT ≠ `sdr-spectrum-fft` | Host-RTL-FFT vs Device-SPEC | `EVID-IQ-2026-11-29-FFT` | Sheets getrennt halten | KNOWN BEFORE TEST |
| TX nicht im RX-Schwerpunkt | Public TX code? | `EVID-IQ-2026-11-29-TXA` | Kategorie A = RX-only | KNOWN BEFORE TEST |

## Kill-Kriterien

**Hypothese H1:** Auf vorhandenem ESP32-S3 liefert esp-sdr reproduzierbare I/Q- oder SPEC-Frames über native USB.

| # | Kill / Widerlegt wenn | Status |
|---|----------------------|--------|
| 1 | Flash/Boot ok, aber kein erfolgreiches `CAP*`/`SPEC` mit CRC-validem Payload in 2 unabhängigen Runs | offen |
| 2 | Capture nur bei gleichzeitigem Wi‑Fi-STA-Traffic möglich / ohne Radio-Init unmöglich und Init zerstört Lab-Host — unbrauchbar als Evidence-Layer | offen |
| 3 | Dump-Pfad auf unserer S3-Rev. dauerhaft `capture_timeout` / Marker unverändert | offen |

## Genutzte Methoden

| Method | Pfad |
|--------|------|
| Hardware-Path Gate | [`methods/hw-path-gate.md`](../../methods/hw-path-gate.md) |
| Modem Dump Capture (neu, draft) | [`methods/esp32-modem-dump-capture.md`](../../methods/esp32-modem-dump-capture.md) |

## Artefakte (dieser Kampagne)

| Datei | Inhalt |
|-------|--------|
| [`evidence.md`](evidence.md) | Evidence-IDs |
| [`claims.yaml`](claims.yaml) | Strukturierte Claims |
| [`SOURCE-MATRIX.md`](SOURCE-MATRIX.md) | Quellen × Aussagen |
| [`DEBUG-TAXONOMY.md`](DEBUG-TAXONOMY.md) | Debug-Begriffsklärung |
| [`ARCHITECTURE.md`](ARCHITECTURE.md) | Signalpfad + Belege |
| [`REGISTERS.md`](REGISTERS.md) | Register-Tabelle |
| [`BUFFER-SAMPLING.md`](BUFFER-SAMPLING.md) | Buffer, Raten, Mathematik |
| [`CONTINUOUS-AND-FFT.md`](CONTINUOUS-AND-FFT.md) | Ring / SPEC / IQS |
| [`IQ-FORMAT.md`](IQ-FORMAT.md) | Word-Layout |
| [`TX-SEPARATION.md`](TX-SEPARATION.md) | A/B/C/D |
| [`POC-PLAN-S3.md`](POC-PLAN-S3.md) | Lab-Plan |
| [`REPORT.md`](REPORT.md) | Gesamtbericht (wächst) |

Lokaler Upstream-Checkout (nicht SoT, nicht committen): `work/upstream/esp-sdr@3ab3b65`.

## Bezug Inventar

- Sheet [`esp32-undoc-iq-rx`](../../technologies/esp32-undoc-iq-rx/SHEET.md)
- Application [`projects/espargos-espsdr/applications/esp32-undoc-iq-rx.md`](../../projects/espargos-espsdr/applications/esp32-undoc-iq-rx.md)
- Kontrast Host-FFT [`sdr-spectrum-fft`](../../technologies/sdr-spectrum-fft/SHEET.md)
- Prior desk [`espargos-espsdr-2026-foreign`](../espargos-espsdr-2026-foreign/)

## Knowledge Feedback

| Lab/Field | Neue Evidence-ID | Zurück in |
|-----------|------------------|-----------|
| Desk code forensics 2026-11-29 | `EVID-IQ-2026-11-29-*` | Sheet / Application |
| S3 Lab 2026-11-29 CAP16 | `EVID-IQ-LAB-S3-*`, `C-IQ-008` | Application + Sheet field_evidence bump candidate |
| S3 Lab SPEC blocked | `EVID-IQ-LAB-S3-SPEC`, `C-IQ-011` | FOLLOW-ON: fixed via CT100 `dev6` → `C-IQ-011` FACT |
| CAP/SPEC closed | `C-IQ-008`, `C-IQ-011` | FOLLOW-ON: **A-2026-122** Raw I/Q → BLE 1M PHY reuse |

## Offene Punkte

- `librftest.a` / `adctrig` in gepinntem IDF verifizieren (nicht nur ESPARGOS-Doku)
- esp-web-sdr / Soapy / eSpDR / C5VRX Deep-Dive Pins
- RF↔BT Advertising Korrelation → **A-2026-122** [`esp32-raw-iq-ble-phy-2026-11`](../esp32-raw-iq-ble-phy-2026-11/)
