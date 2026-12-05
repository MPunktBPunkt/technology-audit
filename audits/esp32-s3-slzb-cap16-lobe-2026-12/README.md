# A-2026-160 — two CAP16 snapshots during an SLZB flood carry an off-DC lobe

```yaml
id: esp32-s3-slzb-cap16-lobe-2026-12
audit_id: A-2026-160
title: At LO label 2405, two flood snapshots show a lobe near -7.3 MHz and the idle snapshots do not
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
  - esp32-slzb-802154-iq-capture-2026-12
note: >
  Existing CAP16 path on .88, firmware 0.3.4. SLZB-06 broadcast requests
  while zigbee.0 was stopped, then the adapter was started again.
  No AGC call, no dump_once, no .89. A-2026-139 through A-2026-159 were not edited.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Question

Does a controlled SLZB-06 transmission show up as a repeatable CAP16 snapshot on `.88`, and can the existing POWER, PEAK, or BAND trigger select it?

## Evidence

ESP32.esp-capability `docs/evidence/2026-12-05-zigbee-event-capture-88/`.

## FACT

Channel 11 and PAN 5706 were read from the coordinator NIB. Twenty flood snapshots and eleven idle snapshots were taken at the 2405 LO label, 16 MS/s, 16380 samples. Two flood snapshots have their analyzer peak at −7.273 MHz and −7.289 MHz, with half-power widths 1.10 MHz and 1.12 MHz. None of the eleven idle snapshots do. Stock POWER at threshold 40 hit every idle window. The default ±2 MHz BAND window did not mark the second lobe.

## INFERENCE

The lobe is associated with the flood window. That does not identify the waveform and does not prove an absolute LO frequency.

## UNKNOWN

Frame contents, which temperature sensor, if either, would have produced the same lobe, and the reporting interval. Neither sensor temperature changed during the captures.

## NOT_PROVEN

802.15.4 decode. A reliable per-request capture. A pretrigger. Sensor attribution.

## Next gate

Not started. No 15B and no 15C. A later capture can keep the same path and test whether the lobe appears and disappears with a single request, still without a new ring buffer.
