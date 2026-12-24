# A-2026-163 — the grid label sets the PLL word, and the CAP16 peak does not follow the Fritz channel

```yaml
id: esp32-s3-wlan-rf-label-2026-12
audit_id: A-2026-163
title: With the FritzBox left on channel 11, CAP16 peaks do not track 2462 MHz minus the RX label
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
  - esp32-s3-rx-freq-label-2026-12
  - esp32-s3-rf-softap-channel-2026-12
note: >
  Product PLLPROBE and CAP16 on .88, firmware 0.3.4. The FritzBox channel
  was not changed. No offset path, no .89. A-2026-139 through A-2026-162
  were not edited.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Question

With the access point left on configured channel 11, does the CAP16 spectrum move as 2462 MHz minus the RX label, and does that fix the LO or the −7.3 MHz offset?

## Evidence

ESP32.esp-capability `docs/evidence/2026-12-05-wlan-rf-frequency-correlation-88/`.

## FACT

The TR-064 channel stayed 11, auto-selection stayed on, and the STA reported second channel 0. Eighty CAP16 windows were taken at seven labels. Where the probe returned a non-zero word, it matched the recorded truncating formula, including 2467 and 2472. The 90 percent off-DC span stayed near 14.8 MHz and the energy center stayed near 0 at every label. Repeated narrow bins do not equal 2462 MHz minus the label.

## INFERENCE

Those full-band spans are the floor of a quiet window, not a measured WLAN channel sliding through baseband. The narrow lines are in the captures. They are not identified as the access point.

## UNKNOWN

Absolute LO. Radiated center. Whether the lines are spurs. The words at labels 2437 and 2462 on this pass.
