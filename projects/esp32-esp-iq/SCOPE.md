# Project Scope: esp32-esp-iq

```yaml
project_id: esp32-esp-iq
title: ESP32.esp-iq — Hub IQ Capture Module
repos:
  - MPunktBPunkt/ESP32.esp-iq
status: active
```

## Zweck

Ein **gekapseltes esp-hub Feature-Modul** für Raw-IQ / CAP16 Instrumentierung auf ESP32-S3, wiederverwendbar für RF-/PHY-Audits — ohne RFMonitor-Merge und ohne Host-Visualisierung in der Firmware.

## Systeme und Grenzen

| System | Rolle | Im Scope? |
|--------|-------|-----------|
| ESP32.esp-hub / esp-hub-base | Plattform-Core | ja (vendor) |
| ESP32.esp-iq `IqModule` | Capture control + transport | ja |
| ESPARGOS esp-sdr@3ab3b65 | Dump/CAP16 Provenance + Adapter | ja (reuse/adapter) |
| esp32-iq-capture | Host IQCAP/FFT/Viz | Grenze (nicht dieses Repo) |
| esp32.rfmonitor | Env monitor | nein (sibling) |
| BLE PDU decoder | Host/A-122 | nein (v1) |
| TX playback | A-2026-123 | nein (v1) |

## Nicht-Ziele

- Greenfield-Firmware ohne Hub
- IQ in RFMonitor / MeasSession
- Continuous 80 MS/s Host stream
- HTTP/SSE Bulk-IQ
- C# Analyse-UI in diesem Repo

## Quellen

| Quelle | Bemerkung |
|--------|-----------|
| A-2026-121…124 | Fachliche Priors |
| esp32.wireguard | Modul-/Consumer-Muster |
| ESP32.esp-hub 1.12.0 | Base pin target |
