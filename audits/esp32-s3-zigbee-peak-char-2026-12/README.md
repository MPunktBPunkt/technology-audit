# A-2026-161 — the −8…−6 MHz lobe is rare, and PEAK does not select it cleanly

```yaml
id: esp32-s3-zigbee-peak-char-2026-12
audit_id: A-2026-161
title: One hundred flood snapshots at LO label 2405 yield three lobes; PEAK TPR stays low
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
  - esp32-s3-slzb-cap16-lobe-2026-12
note: >
  Repeat of the existing CAP16 path on .88, firmware 0.3.4, with a longer
  flood. No new trigger, no PLLPROBE, no .89. A-2026-139 through A-2026-160
  were not edited.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Question

Does the off-DC lobe from A-2026-160 repeat across a longer controlled flood, and does the existing PEAK trigger separate it from idle at more than one `min_rms`?

## Evidence

ESP32.esp-capability `docs/evidence/2026-12-05-zigbee-peak-characterization-88/`.

## FACT

Channel 11 and PAN 5706 were read again. One hundred flood snapshots and twenty idle snapshots used `IQ CFG 16380 6 2405` and `CAP16`. CRC matched on every payload. Three flood snapshots have an analyzer peak in −8…−6 MHz (−6.559, −7.447, −7.381 MHz). None of the twenty idle snapshots do. Half-power widths are 1.16, 1.17, and 1.04 MHz. PEAK at `min_rms` 15 hits 15/100 flood windows and 1/20 idle windows. At `min_rms` 80 it hits 1/100 and 0/20, and that one hit is not one of the three lobe windows. A symbol-0 O-QPSK chip correlation does not beat a bit-reversed control or an idle window.

## INFERENCE

The three lobes are associated with the period when the coordinator was accepting broadcasts. The same period also contains sensor temperature updates, so the lobes are not identified as coordinator frames. The peak is not a stable −7.3 MHz tone, and the position inside the 1023.75 µs snapshot is not stable.

## UNKNOWN

Absolute RF frequency. Which transmitter produced the three lobes. Air time relative to the dump. Why the other 97 flood windows do not show the lobe.
