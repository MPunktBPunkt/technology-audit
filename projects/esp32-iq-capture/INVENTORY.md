# Project Inventory: esp32-iq-capture

```yaml
project_id: esp32-iq-capture
updated: 2026-11-29
reviewed_commit: "ESPARGOS/esp-sdr@3ab3b65 (FW pin); host TBD"
profile: lab-tool
pilot_order: [esp32-undoc-iq-rx, sdr-spectrum-fft]
```

**Reuse / Match:**

| Signal | Ziel-Sheet | Aktion |
|--------|------------|--------|
| S3 dump → CAP16 → host IQ | `esp32-undoc-iq-rx` | **reuse** (A-2026-121 FACT) |
| Host FFT / spectrum viz | `sdr-spectrum-fft` | **reuse concepts**; own C# impl |
| Polar / Tone / Raw IQ TX | A-2026-123 contracts | **consumer only** (RX instrument) |

Kampagne: [`esp32-iq-capture-2026-11`](../../audits/esp32-iq-capture-2026-11/) (A-2026-124).

## Übersicht

| Slug | Name | Primary | Status | Coverage | Sheet | Application |
|------|------|---------|--------|----------|-------|-------------|
| `esp32-undoc-iq-rx` | Undoc I/Q RX Dump | A | applied | partial | [SHEET](../../technologies/esp32-undoc-iq-rx/SHEET.md) | [app](applications/esp32-undoc-iq-rx.md) |
| `sdr-spectrum-fft` | Spectrum/FFT methods | A | observed | none | [SHEET](../../technologies/sdr-spectrum-fft/SHEET.md) | — (host viz later) |

## Coverage-Lücken

| Bereich | Warum offen | Nächster Schritt |
|---------|-------------|------------------|
| C# Host Client | noch nicht implementiert | A-2026-124 Phase 1 code |
| IQCAP format freeze | Spec draft only | PROTOCOL + VALIDATION |
| Absolute amplitude | no cal | remain UNKNOWN |
| Continuous IQS viz | low rate / separate | later if needed |
