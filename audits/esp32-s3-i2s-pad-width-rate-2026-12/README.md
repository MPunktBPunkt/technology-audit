# A-2026-141 — ESP32-S3 I2S pad width and rate

```yaml
id: esp32-s3-i2s-pad-width-rate-2026-12
audit_id: A-2026-141
title: ESP32-S3 I2S pad width and rate
project_id: esp32-esp-iq
started: 2026-12-04
ended: 2026-12-04
status: evidence
profile: lab-tool
environment: lab
standard_version: "0.7.2"
product_repo: ESP32.esp-capability
technologies:
  - esp32-s3-silicon
related_audits:
  - esp32-s3-i2s-pad-loopback-2026-12
note: >
  Two runs each of PERIPHERAL.I2S.WIDTH and PERIPHERAL.I2S.RATE on .88,
  capability 0.6.0 b81156ea1fa8, IDF v5.5.5. Same GPIO4 pad as A-2026-140.
  No external wire. The board was restored to esp-iq 0.3.4.
  A-2026-139 and A-2026-140 were not reused.
```

How far the already matched I2S0 pad path goes in width, slot count, and sample rate. 288 kHz is the highest tested match, not a silicon maximum.

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Scope

- In scope: one board, MAC `68:b6:b3:29:33:9c`, GPIO4 dout and din, Philips, the widths and rates the two commands actually ran.
- Out of scope: an external jumper, BCLK or WS on a header pin, any rate the driver was not asked to configure, CAP16, IQ, RF, PLL, BLE, and Zigbee.

## Exit-Kriterien

| # | Kriterium | Status |
|---|-----------|--------|
| 1 | The 16-bit stereo 48 kHz reference matched before the variants and again after them | met |
| 2 | Each accepted width and rate has a compare count and a mismatch count | met |
| 3 | A driver reject is not recorded as a mismatched pattern | met |
| 4 | 288 kHz is named as the highest tested match, not as a hardware maximum | met |
| 5 | `.88` is back on esp-iq 0.3.4 and `.89` was not opened | met |

## Offene Punkte

- No rate from 289 kHz through 335 kHz was configured.
- 768 kHz and above were not sent to the driver after 384 kHz was rejected.
- No external wire. BCLK and WS were not brought out.
- This sample rate is not an IQ or CAP16 rate.

## Kill-Kriterien

```text
NO JUSTIFIED KILL CRITERION
Begründung: A matching pattern and a driver reject are different results.
A later rate inside the untested gap does not erase the matches below 288 kHz.
```
