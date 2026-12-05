# A-2026-168 — relative RX detection against TX IQ amplitude

```yaml
id: esp32-s3-rx-detection-threshold-2026-12
audit_id: A-2026-168
title: CAP16 level on the .89 to .88 path is not monotone in TX IQ amplitude
project_id: esp32-esp-iq
started: 2026-12-05
ended: 2026-12-05
status: evidence
profile: lab-tool
environment: lab
standard_version: "0.7.2"
product_repo: ESP32.esp-iq
technologies:
  - esp32-s3-silicon
related_audits:
  - esp32-s3-ota-iq-phy-2026-12
  - esp32-s3-ota-iq-mod-2026-12
  - esp32-s3-ota-nco-txrx-2026-12
note: >
  A-2026-166 showed a working relative complex OTA IQ path from .89 to .88.
  A-2026-168 measures how the existing POWER, PEAK, BAND, and IQ detectors
  behave as the TX IQ amplitude changes. It does not assign an absolute RF
  level or a dBm threshold. A-2026-139 through A-2026-167 were not edited.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Question

How weak can a defined 1 MHz IQ tone still be, judged only by TX IQ amplitude, and which existing detector has the better detection probability and false-alarm probability?

## Evidence

ESP32.esp-capability `docs/evidence/2026-12-05-rx-detection-threshold-88-89/`.

## FACT

Eight hundred counted CAP16 windows, 25 ON and 25 OFF at each of sixteen TX amplitudes. Stock POWER, BAND, and IQ detect every ON window. Their false-alarm rates on 400 OFF windows are 0.155, 0.9925, and 0.2725. The ON median RMS stays between 55 and 87 and is not monotone: amplitude 1 is 78.6, close to amplitude 300. A POWER score of 80 has pooled false alarms 3/400 and is not a single amplitude threshold. The repeat at amplitude 30 is 24/25.

## INFERENCE

TX IQ amplitude is not a control that orders the CAP16 level. A single relative detection threshold was not established. POWER is the best of the four existing detectors. The correlation reference is blind outside its ±5 kHz search and is not a weaker-signal limit.

## UNKNOWN

Absolute RF frequency, absolute TX power, and the level at the RX port.
