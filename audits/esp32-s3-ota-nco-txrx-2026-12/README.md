# A-2026-165 — an OTA NCO step on .89 moves the CAP16 peak on .88 by the same step

```yaml
id: esp32-s3-ota-nco-txrx-2026-12
audit_id: A-2026-165
title: A short IQ tone on .89 shifts the .88 CAP16 peak by about the same 1 MHz step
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
  - esp32-s3-rf-offset-rx-2026-12
  - esp32-s3-wlan-rf-label-2026-12
note: >
  Existing NCO-IQ-TX image on .89, product CAP16 on .88 firmware 0.3.4.
  WLAN stayed on channel 11. Zigbee stayed on channel 11. .89 was restored
  to esp-iq 0.3.8. A-2026-139 through A-2026-164 were not edited.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Question

Does a known IQ-tone step on `.89` move a CAP16 peak on `.88` by about the same step, over the air, without claiming the absolute carrier or the power?

## Evidence

ESP32.esp-capability `docs/evidence/2026-12-05-ota-tx-rx-88-89/`.

## FACT

Channel 1 was the only TX tune. The buffer tones were 1, 2, and 3 MHz. ON peaks sit on those baseband frequencies. OFF windows do not. The 1-to-2 MHz and 2-to-3 MHz steps are about +1 MHz. `.89` was stopped and restored to esp-iq 0.3.8.

## INFERENCE

The ON peak is the IQ tone, seen through the air, on the product CAP16 path at the 2412 label.

## UNKNOWN

Absolute TX RF frequency. Absolute TX power. Whether `START` also keys a PHY tone at the channel label.

## Result

PASS for the relative OTA correlation. Not a calibrated transmitter.
