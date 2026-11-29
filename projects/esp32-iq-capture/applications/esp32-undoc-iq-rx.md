# Project Application: esp32-undoc-iq-rx in esp32-iq-capture

```yaml
project_id: esp32-iq-capture
tech_slug: esp32-undoc-iq-rx
status: active
sheet: ../../../technologies/esp32-undoc-iq-rx/SHEET.md
audit: ../../../audits/esp32-iq-capture-2026-11/
maturity:
  technology: R1
  implementation: R0
  field_evidence: R0
  reusability: W2
```

## Rolle

Host-seitiges **Messfrontend**: bestehende esp-sdr S3-Burst-FW (A-2026-121 Pin) liefert CAP16; dieses Projekt baut den kleinsten C#-Client + IQCAP + Visualisierung — ohne ESP-SDR-Webstack.

## Architektur / Datenfluss

```text
RF → S3 dump engine → SRAM 0x3fcd0000 → CAP16 (I,-Q) int8
  → USB/UART → Host decode + CRC → complex float
  → IQCAP file / Spectrum / Waterfall / IQ scatter / phase helpers
```

## Ebene C (geplant)

| Claim | Evidence | Status |
|-------|----------|--------|
| CAP16 CRC path reused from A-2026-121 | A-2026-121 `C-IQ-008` | FACT (prior) |
| Host viz produces relative dBFS spectrum | A-2026-124 Lab | offen |
| Tool verifies A-2026-123 IQ-01…05 | A-2026-123 + 124 | offen |

## Offene Fragen

- Native USB vs UART host preference for C# SerialPort
- CAP16 vs CAP20 for TX verification fidelity
