# A-2026-169 — real-RF lines in CAP16, without a PHY name

```yaml
id: esp32-s3-real-rf-phy-fingerprint-2026-12
audit_id: A-2026-169
title: Two narrow CAP16 lines repeat, and neither is a proved WLAN or Zigbee PHY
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
  - esp32-s3-rx-detection-threshold-2026-12
  - esp32-s3-wlan-rf-label-2026-12
  - esp32-s3-rf-offset-rx-2026-12
  - esp32-s3-zigbee-peak-char-2026-12
note: >
  A-2026-169 asks which CAP16 features separate the lab's real WLAN,
  Bluetooth, and Zigbee signals. The run records two narrow lines and the
  known artifact positions. It does not name a PHY. A-2026-139 through
  A-2026-168 were not edited.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Question

Which measurable CAP16 features separate the signals actually present while WLAN, the Zigbee sensors, and the nearby Bluetooth stick are left as they are?

## Evidence

ESP32.esp-capability `docs/evidence/2026-12-05-real-rf-phy-fingerprint-88/`.

## FACT

332 valid windows. A loud two-sided line near ±450 kHz fills the labels 2400, 2405, and 2410, stays loud with the coordinator off, and stays at that hertz at 40 and 80 MS/s. A quiet one-sided line at +1.257 MHz fills label 2462 and a matching offset appears at the ±5 MHz neighbors. No window has a 10 dB lobe wider than 2.5 MHz. The +4 MHz bins are +Fs/4. The −8 MHz bins at label 2472 are ±Fs/2 and the 2400-arithmetic fold together.

## INFERENCE

The two lines are distinguishable from each other and from the artifact bins by RMS, I/Q balance, and sideband count. The loud line does not follow the programmed label. The quiet line does. Neither fact assigns a protocol.

## UNKNOWN

The transmitter of either line, the absolute RF frequency, and Bluetooth. A controlled Bluetooth stimulus was not run.
