# A-2026-180 — The product page is an instrument for the CAP16 spectrum

```yaml
id: esp32-s3-instrument-ui-2026-12
audit_id: A-2026-180
title: esp-iq product page separates spectrum, generator, and loopback
project_id: esp32-esp-iq
started: 2026-12-07
ended: 2026-12-07
status: evidence
profile: lab-tool
environment: lab
standard_version: "0.7.2"
product_repo: ESP32.esp-iq
technologies:
  - esp32-s3-silicon
related_audits:
  - esp32-s3-product-spectrum-2026-12
  - esp32-s3-product-loopback-2026-12
  - esp32-s3-web-ui-integration-2026-12
  - esp32-s3-tx-product-surface-2026-12
note: >
  Instrument layout at esp-iq 96d87e6 on the existing firmware 0.4.0. ACQUIRE is one
  CAP16 and its FFT. Center and span crop that plot. TX START repeats
  until TX STOP. A one-buffer burst and a hardware trigger are not
  product commands. A browser was not opened. A-2026-121 through
  A-2026-179 were not edited. esp-capability was not changed.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Frage

Kann die Produktseite wie ein Messgerät bedient werden, ohne eine Funktion zu zeichnen, die die Firmware 0.4.0 nicht hat?

## Drei Ebenen

| Ebene | Ergebnis |
|---|---|
| Capability proven | unverändert. Relative OTA bleibt in A-2026-165, A-2026-166, A-2026-167 und A-2026-176 |
| Product interface executed | Drei Modi. Spectrum, Signalgenerator, Loopback. Diagnostics liegt hinter einem zweiten Eintrag |
| Hardware verification passed | Zwei CAP16-Fenster auf `.88`, TX Start und Stop auf `.89`, beide Loopback-Richtungen |

## Was dieser Lauf gezeigt hat

Ohne Sender ist der Peak der stärkste Bin des Fensters. Einmal -7337890.625 Hz, einmal 1158203.125 Hz. Mit dem IQ10-Ton im Loopback liegen beide Richtungen auf 1000000 Hz, Bin 512.

`TX START` meldet `running=1`. `TX STOP` meldet `running=0`. Ein Einzelblock ist kein Kommando.

Ein Klick und eine schmale Fensterbreite sind NOT_TESTED.

## Was UNKNOWN bleibt

Absolute RF, dBm, EIRP, PHY. Ob die Fläche im Browser und unter 860 px so aussieht, wie das Stylesheet es stapelt.

## Bewusst nicht dieser Lauf

Eine neue Modulation, eine absolute Frequenz, eine dBm-Skala, ein Hardware-Trigger, eine Firmwareänderung, eine Änderung an esp-capability.
