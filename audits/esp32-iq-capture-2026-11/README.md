# Audit Campaign: ESP32-S3 IQ Capture & RF Visualization

```yaml
id: esp32-iq-capture-2026-11
audit_id: A-2026-124
project_id: esp32-iq-capture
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
related_audits:
  - esp32-raw-iq-modem-capture-2026-11
  - esp32-raw-iq-ble-phy-2026-11
  - esp32-s3-tx-phy-2026-11
  - espargos-espsdr-2026-foreign
upstream_pins:
  ESPARGOS/esp-sdr: "3ab3b65bb62f2d9427ee33c2c3b627427e729294"
reuse_outcomes:
  reused:
    - esp32-undoc-iq-rx
    - methods/esp32-modem-dump-capture.md
    - A-2026-121 CAP16/SPEC Lab
  new:
    - IQCAP host container
    - C# capture/viz client (planned)
  not_helped: []
  process: >
    Reuse-first: keep esp-sdr burst FW; write minimal host + viz.
    Do not reinvent dump engine. Serve A-2026-123 as RX instrument.
  decisions_touched:
    - reuse-esp-sdr-fw-first
    - csharp-host-not-gnuradio-v1
    - burst-not-continuous-80msps
    - relative-dbfs-not-dbm
    - no-ble-decoder-in-v1
    - rfmonitor-not-iq-backend
    - a124-separate-from-rfmonitor
```

## Ziel

**Leitfrage:** Wie wenig Software brauchen wir, um den öffentlich nachvollziehbaren ESP32-S3-Modem-IQ-RX-Pfad als eigenes, reproduzierbares HF-Messfrontend zu verwenden?

```text
RF → S3 dump → SRAM → CAP16 → USB → PC → Spectrum / Waterfall / IQ / IQCAP
```

Nicht ESP-SDR ersetzen. Parallel zu **A-2026-123** (TX), nicht als Ersatz.

## Abgrenzung

| | A-2026-121 | A-2026-122 | A-2026-123 | **A-2026-124** |
|--|------------|------------|------------|----------------|
| Fokus | Dump engine Lab FACT | BLE PHY from IQ | TX contracts | **Host tool + viz** |
| Out | Host GUI | Wi‑Fi OFDM | Freiraum-TX | Continuous 80 MS/s stream |

## Scope

| In | Out |
|----|-----|
| Phase-0 forensics: FW vs protocol vs host | Fork entire esp-web-sdr |
| Reuse matrix | Absolute dBm |
| C#/.NET minimal client plan | GNU Radio as v1 dependency |
| IQCAP format draft | BLE decoder in v1 |
| Spectrum / waterfall / IQ / phase helpers | Continuous lossless host IQ |
| Lab RX-01…04 + serve A-123 IQ-01…05 | New dump-engine firmware unless justified |

## Exit-Kriterien

| # | Kriterium | Status |
|---|-----------|--------|
| 1 | Phase-0 Bestandsaufnahme + Reuse-Matrix | **done** (Desk) |
| 2 | PROTOCOL / IQ-FORMAT / ARCHITECTURE (tool view) | **done** (Desk) |
| 3 | IQCAP format draft | **done** (draft) |
| 4 | HOST-PLAN C# minimal | **done** (Desk) |
| 5 | Minimal capture client implements CAP16 CRC path | offen |
| 6 | Spectrum + IQ scatter + time + waterfall | offen |
| 7 | Lab RX-01…04 | offen |
| 8 | Offline reload identical analysis | offen |
| 9 | Usable as A-2026-123 RX instrument | offen |
| 10 | `ta-assist index` | nach Scaffold |

## Decision Trace

| Entscheidung | Frage | Evidence | Konsequenz | Wissenszeitpunkt |
|--------------|-------|----------|------------|------------------|
| Keep esp-sdr FW first | Need new FW? | A-2026-121 CAP16 FACT | Host-only v1 | KNOWN BEFORE TEST |
| C# not GR v1 | Host language? | User skill / lab tools | .NET Serial + FFT | KNOWN BEFORE TEST |
| Burst workflow | Continuous 80 MS/s? | A-2026-121 CONT REJECTED | Capture→transfer→analyze | KNOWN BEFORE TEST |
| dBFS not dBm | Calibrated power? | no cal chain | relative spectrum only | KNOWN BEFORE TEST |
| No BLE in v1 | Decoder needed? | A-2026-122 separate | viz first | KNOWN BEFORE TEST |
| RFMonitor ≠ IQ backend | Extend rfmonitor? | REUSE-FORENSICS desk | A-124 separate; soft hybrid = swap/2nd board | KNOWN BEFORE TEST |

## Kill-Kriterien

**Hypothese H1:** Mit unveränderter esp-sdr S3-Burst-FW reicht ein schmaler Host-Client für reproduzierbare IQCAP+Spectrum.

| # | Kill wenn | Status |
|---|-----------|--------|
| 1 | CAP16 CRC path nicht stabil vom geplanten Host-Stack (3/3 fails vs A-121 baseline) | offen |
| 2 | Ohne WebSDR/Soapy keine brauchbare Viz möglich — **unlikely kill**; would force scope expand | offen |

```text
NO JUSTIFIED KILL for "must rewrite firmware" at Phase 0 —
A-2026-121 already MEASURED CAP16 on .88 with this FW pin.
```

## Artefakte

| File | Role |
|------|------|
| [`PHASE0-FORENSICS.md`](PHASE0-FORENSICS.md) | FW / protocol / host split |
| [`REUSE-MATRIX.md`](REUSE-MATRIX.md) | Übernehmen / vereinfachen / neu |
| [`ARCHITECTURE.md`](ARCHITECTURE.md) | End-to-end tool chain |
| [`PROTOCOL.md`](PROTOCOL.md) | Minimal command subset |
| [`IQ-FORMAT.md`](IQ-FORMAT.md) | Packing + (I,-Q) rule |
| [`IQCAP-FORMAT.md`](IQCAP-FORMAT.md) | Offline container draft |
| [`HOST-PLAN.md`](HOST-PLAN.md) | C#/.NET v1 |
| [`VALIDATION.md`](VALIDATION.md) | RX-01…04 + A-123 hook |
| [`claims.yaml`](claims.yaml) | C-CAP-* |
| [`evidence.md`](evidence.md) | Cross-refs + desk IDs |
| [`SOURCE-MATRIX.md`](SOURCE-MATRIX.md) | Pins |
| [`RAW-DECISION.md`](RAW-DECISION.md) | Compact Phase-0 answer |
| [`RFMONITOR-REUSE-FORENSICS.md`](RFMONITOR-REUSE-FORENSICS.md) | esp32.rfmonitor code map + reuse ratings |
| [`RFMONITOR-IQ-ARCHITECTURE.md`](RFMONITOR-IQ-ARCHITECTURE.md) | Radio/transport/session conflicts |
| [`RFMONITOR-VS-A124.md`](RFMONITOR-VS-A124.md) | Boundary + decision matrix |
| [`DECISION.md`](DECISION.md) | B + soft hybrid; RX-01 path |

## Bezug

- A-2026-121 [`esp32-raw-iq-modem-capture-2026-11`](../esp32-raw-iq-modem-capture-2026-11/)
- A-2026-122 [`esp32-raw-iq-ble-phy-2026-11`](../esp32-raw-iq-ble-phy-2026-11/)
- A-2026-123 [`esp32-s3-tx-phy-2026-11`](../esp32-s3-tx-phy-2026-11/) — Tool = RX for IQ-01…05
