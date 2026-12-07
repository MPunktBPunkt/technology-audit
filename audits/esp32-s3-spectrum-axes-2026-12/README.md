# A-2026-181 — The spectrum shows relative dB and the mix-down command

```yaml
id: esp32-s3-spectrum-axes-2026-12
audit_id: A-2026-181
title: esp-iq spectrum labels the relative-dB axis and the CAP16 mix-down command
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
  - esp32-s3-instrument-ui-2026-12
  - esp32-s3-product-spectrum-2026-12
note: >
  Axis labels and the USB device list at esp-iq 660f6d4 on firmware
  0.4.0. Center 0 is baseband. The CAP16 command label is 2412 MHz,
  nominal Wi-Fi channel 1. That label is not a measured carrier.
  The Y axis is relative dB. A browser was not clicked. A-2026-121
  through A-2026-180 were not edited. esp-capability was not changed.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Frage

Sieht man an der Spectrum-Anzeige die relative Pegelskala und das Kommando, mit dem das Band heruntergemischt wird?

## Was dieser Lauf gezeigt hat

Die Y-Achse bekommt Zahlen in relativen dB. 0 dB ist der stärkste Bin der FFT. Das ist kein dBm.

Center 0 MHz bleibt Basisband. Jedes ACQUIRE sendet weiter das bestehende Label 2412 MHz. Das ist der nominale Wi-Fi-Kanal 1. Die Seite zeigt das als Mix-down-Kommando.

Die Geräteliste kommt aus der USB-Seriennummer und öffnet den Port nicht. READ öffnet den Port. Beide Boards meldeten im Banner 0.4.0.

Ein Klick im Browser ist NOT_TESTED.

## Was UNKNOWN bleibt

Absolute RF, dBm, EIRP, PHY. Ob die Tick-Zahlen im Browser so sitzen, wie das Canvas sie zeichnet.
