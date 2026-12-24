# A-2026-166 — OTA IQ waveforms from .89 form constellations in CAP16 on .88

```yaml
id: esp32-s3-ota-iq-mod-2026-12
audit_id: A-2026-166
title: Rectangular BPSK, QPSK, 8-PSK, and 16-QAM from .89 form occupied clusters in CAP16 on .88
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
  - esp32-s3-ota-nco-txrx-2026-12
note: >
  Same NCO-IQ-TX image and the same product CAP16 path as A-2026-165.
  WLAN stayed on channel 11. Zigbee stayed on channel 11. .89 was restored
  to esp-iq 0.3.8. A-2026-139 through A-2026-165 were not edited.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Question

Which controlled complex IQ waveforms from `.89` does the `.88` CAP16 path return as occupied constellations, without treating the channel-1 label as a measured carrier?

## Evidence

ESP32.esp-capability `docs/evidence/2026-12-05-ota-iq-mod-88-89/`.

## FACT

T0, BPSK, QPSK, 8-PSK, and 16-QAM each passed the gate that was fixed before the run. The ON windows contain 2, 4, 8, and 16 occupied clusters. QAM4 is the same four points as the documented QPSK and was not sent again. `.89` was stopped and restored to esp-iq 0.3.8.

## INFERENCE

Those clusters are the loaded IQ symbols, seen through the air, on the product CAP16 path at the 2412 label.

## UNKNOWN

Absolute TX RF frequency. Absolute TX power and EIRP. A standards WLAN, Zigbee, BLE, or SDR link.

## Result

PASS for the relative constellations. Not a calibrated transmitter and not a standards modem. 8-PSK is the loosest stage: one window has SER 14/96.
