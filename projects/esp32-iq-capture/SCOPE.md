# Project Scope: esp32-iq-capture

```yaml
project_id: esp32-iq-capture
title: ESP32-S3 IQ Capture & RF Visualization
repos: []   # Host tool repo TBD; firmware pin ESPARGOS/esp-sdr@3ab3b65 initially
status: active
```

## Zweck

Einen ESP32-S3 so betreiben, dass Roh-I/Q reproduzierbar aufgenommen, über USB/UART zum PC übertragen, gespeichert und als Spectrum / Waterfall / I/Q-Zeit / IQ-Scatter visualisiert werden — als **Lab-Messwerkzeug**, nicht als Voll-SDR-Produkt.

Später: unabhängige Verifikation für **A-2026-123** TX (IQ-01…05 Loopback).

## Systeme und Grenzen

| System | Rolle | Im Scope? |
|--------|-------|-----------|
| ESPARGOS esp-sdr burst FW (S3) | RX dump + CAP16 | ja (reuse first) |
| Host C#/.NET Capture Client | Serial, decode, save, viz | ja |
| IQCAP Container | Offline-Analyse | ja |
| GNU Radio | optional later | nein (v1) |
| Continuous 80 MS/s host stream | — | **nein** (REJECTED myth) |
| Absolute dBm calibration | — | nein |
| BLE decoder in v1 | — | nein (BLE nur Testsignal) |
| TX firmware | — | nein (A-2026-123); Tool ist RX-Instrument |

## Nicht-Ziele

- ESP-SDR / WebSDR / Soapy vollständig forken
- Continuous lossless 80 MS/s USB IQ
- dBm / kalibrierte Leistung
- BLE-PHY in der ersten Host-Version

## Quellen

| Quelle | Bemerkung |
|--------|-----------|
| A-2026-121 | CAP16/SPEC Lab FACT auf `.88` |
| A-2026-122 | Normalizer + BLE forensics consumer |
| A-2026-123 | TX tests need this RX tool |
| ESPARGOS/esp-sdr@3ab3b65 | Protocol + dump engine |
| h0m3us3r/eSpDR | Provenance / contrast |

## Prioritäten

1. Minimal host client on existing FW  
2. IQCAP + Spectrum  
3. Waterfall / IQ scatter / phase helpers  
4. Lab RX-01…04 + SA cross-check  
5. Serve A-123 TX verification  
