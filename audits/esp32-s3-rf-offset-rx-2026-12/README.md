# A-2026-164 — the offset call writes the off-grid word, and one CAP16 line moves with it

```yaml
id: esp32-s3-rf-offset-rx-2026-12
audit_id: A-2026-164
title: set_rf_freq_offset writes the off-grid PLL word, and one CAP16 line tracks a 3 MHz step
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
  - esp32-s3-wlan-rf-label-2026-12
  - esp32-s3-rx-freq-label-2026-12
note: >
  PLLPROBE offset and PLLCAP offset on .88, firmware 0.3.4. No .89.
  The FritzBox channel was not changed. A-2026-139 through A-2026-163
  were not edited.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Question

Does the existing offset command put the RFPLL word on the off-grid formula value, and does a CAP16 line then move by the opposite of that step?

## Evidence

ESP32.esp-capability `docs/evidence/2026-12-05-rf-offset-rx-88/`.

## FACT

Off-grid labels 2407, 2405, and 2402 call the offset path. The edge moves from `306666` to `303bbb`, `302aaa`, and `301111`. Those are the truncating formula words. Label 2412 does not call it and stays on `306666`. A narrow line stays within one bin of −5 MHz at 16, 40, and 80 MS/s under the 2405 label, and within one bin of −2 MHz at the 2402 label. The fraction of the sample rate changes, so the line is not ±Fs/4 or ±Fs/2. The line is present with the Zigbee coordinator stopped.

## INFERENCE

The 3 MHz step between those two labels is relative movement of one baseband line with the requested tune. The emitter is not identified. A word that matches the formula is not a measured LO.

## UNKNOWN

Absolute RX frequency. Whether the line is an external radio or a spur that follows the programmed word. Anything about a transmit from `.89`.

## NOT_EXECUTED

`.89` was not opened. The boards are a few centimetres apart, which is antenna coupling, not a defined attenuated conducted path. The FritzBox radio was not turned off.
