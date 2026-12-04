# A-2026-140 — ESP32-S3 I2S pad loopback with a known pattern

```yaml
id: esp32-s3-i2s-pad-loopback-2026-12
audit_id: A-2026-140
title: ESP32-S3 I2S pad loopback with a known pattern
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
  - esp32-system-inventory-2026-12
note: >
  Two HTTP runs of PERIPHERAL.I2S.LOOPBACK on .88, capability 0.5.0
  bbc4849a7233, IDF v5.5.5. Dout and din were both GPIO4. No external
  wire. The board was restored to esp-iq 0.3.4. A-2026-139 was not reused.
```

I2S0 on this ESP32-S3 returned a known 16-bit stereo pattern through GPIO4. The path is the pad, not a cable and not an IQ capture.

Narrative is this file. Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Scope

- In scope: one board, MAC `68:b6:b3:29:33:9c`, Philips 16-bit stereo, rates 8, 16, and 48 kHz, dout and din on GPIO4, BCLK and WS left unpinned.
- Out of scope: an external jumper, a second GPIO, 24-bit, 32-bit, mono, any rate above 48 kHz, CAP16, IQ, RF, PLL, BLE, and Zigbee.

## Exit-Kriterien

| # | Kriterium | Status |
|---|-----------|--------|
| 1 | The same boot shows sent, received, and compared counts and a mismatch count | met |
| 2 | The classification is PASS / MEASURED only where the compare matched | met |
| 3 | 48 kHz is recorded as the ladder top, not as a silicon maximum | met |
| 4 | `.88` is back on esp-iq 0.3.4 and `.89` was not opened | met |

## Offene Punkte

- No external wire was fitted. A two-pin cable remains untested.
- Rates above 48 kHz were not run on this pad.
- 24-bit, 32-bit, and mono were not repeated on GPIO4.
- Frame 0, two samples, sits in front of the marker and was not in the numeric compare.
- This rate is not an IQ sample rate and not a CAP16 result.

## Kill-Kriterien

```text
NO JUSTIFIED KILL CRITERION
Begründung: The compare either matches the stored pattern or it does not.
A later wire test does not erase this pad result.
```
