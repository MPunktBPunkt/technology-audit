# Inventory — esp32-esp-iq

```yaml
project_id: esp32-esp-iq
updated: 2026-11-29
reviewed_commit: "ESP32.esp-iq 0.1.0 Phase1; hub-base 1.12.0@8201975"
profile: firmware
pilot_order: [esp-hub-base-template, esp-module-host, esp32-undoc-iq-rx]
```

**Reuse / Match:**

| Signal | Ziel-Sheet | Aktion |
|--------|------------|--------|
| esp-hub-base Ableiten / OTA / Web | `esp-hub-base-template` | **reuse** (Phase 1 FACT) |
| BaseModule + UiTab + define gate | `esp-module-host` | **reuse** (like TestUi/WireGuard) |
| S3 dump → CAP16 | `esp32-undoc-iq-rx` | Phase 2 adapter (not yet in FW) |

Ursprung: [ESP32.esp-iq](https://github.com/MPunktBPunkt/ESP32.esp-iq).  
Kampagne: [`esp32-esp-iq-2026-11`](../../audits/esp32-esp-iq-2026-11/) (A-2026-125).

## Übersicht

| Slug | Status | Sheet | Application |
|------|--------|-------|-------------|
| `esp-hub-base-template` | applied | [SHEET](../../technologies/esp-hub-base-template/SHEET.md) | — |
| `esp-module-host` | applied | [SHEET](../../technologies/esp-module-host/SHEET.md) | — |
| `esp32-undoc-iq-rx` | planned (Phase 2) | [SHEET](../../technologies/esp32-undoc-iq-rx/SHEET.md) | — |

## Coverage-Lücken

| Bereich | Warum offen | Nächster Schritt |
|---------|-------------|------------------|
| CAP16 adapter in hub image | Phase 1 explicitly deferred | Phase 2 |
| Host roundtrip | esp32-iq-capture repo TBD | A-2026-124 + Phase 2 |
| Classic ESP32 IQ | unsupported | remain UNKNOWN unless lab |
