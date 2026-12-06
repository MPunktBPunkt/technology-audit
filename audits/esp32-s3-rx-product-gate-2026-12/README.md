# A-2026-173 — proven RX is already in esp-iq 0.3.8

```yaml
id: esp32-s3-rx-product-gate-2026-12
audit_id: A-2026-173
title: The proven RX contract is already in esp-iq 0.3.8; the product gap is the lab command surface
project_id: esp32-esp-iq
started: 2026-12-06
ended: 2026-12-06
status: evidence
profile: planning
environment: desk
standard_version: "0.7.2"
product_repo: ESP32.esp-iq
technologies:
  - esp32-s3-silicon
related_audits:
  - esp32-raw-iq-modem-capture-2026-11
  - esp32-esp-iq-2026-11
  - esp32-iq-analyzer-2026-11
  - esp32-rx-capability-2026-11
  - esp32-s3-rf-adc-capture-run-2026-12
  - esp32-s3-rfpll-source-forensics-2026-12
  - esp32-s3-rx-freq-label-2026-12
  - esp32-s3-wlan-rf-label-2026-12
  - esp32-s3-rf-offset-rx-2026-12
  - esp32-s3-trigger-qam-2026-12
note: >
  Desk reading of esp-iq dddd7aa, technology-audit 0e238c3, and
  esp-capability ae7d2cb. No new capture, no flash, no edit of
  A-2026-121 through A-2026-172. Absolute RF frequency stays UNKNOWN.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Frage

Was fehlt esp-iq 0.3.8, um den bereits belegten RX-Umfang als Produkt zu zeigen, ohne Code aus esp-capability zu kopieren?

## Ergebnis

**RX PRODUCT STATUS: GO WITH SMALL FIXES**

Der belegte RX-Vertrag ist im Quellbaum. Es fehlt keine Capture- oder Analysefunktion. Es fehlt die Trennung dieses Vertrags von den Laborbefehlen im selben Image.

Bereits im Produkt, Firmware oder Host:

- CAP16 über `prepare_rx` → `tune_rx` Pfad 0 → `set_chanfreq`
- Wire-Format `(I,-Q)` int8, CRC, Sample Count, N bis 16380
- Rate-Codes 0 / 1 / 6
- IQTX-Burst auf Port 8745
- Host-RMS, FFT, Peak, Spektrum, Burst-Wasserfall
- Host-Trigger POWER, PEAK, BAND, IQ auf einem fertigen Fenster

Exakt die Lücken:

1. `PLLPROBE`, `PLLCAP`, `PLLHOLD`, `PLLTRACE`, `CAP16NW`, `CADENCE` und `SENTINEL` sind im Firmware-Image 0.3.8 an. `set_rf_freq_offset` hängt nur an diesem Laborpfad.
2. `POST /api/iq/capture` erzwingt 4096 Samples und Rate-Code 0. Der zuletzt belegte Messpfad ist seriell 16380 Samples, Rate 6, Label 2412.
3. Die Host-Defaults sind POWER 40, IQ 60 und PEAK `min_rms` 15. Sie sind nicht die Held-out-Werte 70, 60 und 180 aus A-2026-172, und sie sind keine Hardware-Spezifikation.

Bewusst nicht übernehmen: Off-Grid als Frequenzgeber, NCO-TX, Modulationen, PHY-Decoder, Gain-Force, der 256-Wort-Dump, CSI, I2S und Speicherdurchsatz aus esp-capability `ae7d2cb`.

Weiter UNKNOWN und nicht anzeigen: absolute RF-Frequenz, absolute Leistung, ADC-Rohdump, Hardware-Pretrigger, Ringpuffer zum Host, Dauerstream aus CAP16. Das RFPLL-Wort bleibt Reverse-Engineering-INFERENCE.

## Nächster Commit

Ein Commit in esp-iq, ohne Flash: die sieben Laborbefehle hinter ein Define, Default aus. `prepare_rx`, `pack_iq8`, CRC und IQTX bleiben unverändert.

## Nicht geändert

A-2026-121 bis A-2026-172. esp-iq. esp-capability.
