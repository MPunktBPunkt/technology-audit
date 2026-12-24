# A-2026-149 — ESP32-S3 24-bit channel word and cap-code comparison

```yaml
id: esp32-s3-rf-word-cap-2026-12
audit_id: A-2026-149
title: ESP32-S3 24-bit channel word, 11/11, and the .89 cap bytes
project_id: esp32-esp-iq
started: 2026-12-04
ended: 2026-12-04
status: evidence
profile: lab-tool
environment: desk
standard_version: "0.7.2"
product_repo: ESP32.esp-capability
technologies:
  - esp32-s3-silicon
related_audits:
  - esp32-s3-rf-register-decode-2026-12
  - esp32-s3-rf-softap-channel-2026-12
  - esp32-s3-tune-trace-2026-12
  - esp32-s3-rfpll-basics-vco-2026-12
note: >
  Recheck of the A-2026-147 bytes against the expression reduced from
  rfpll_set_freq in the pll-probe report. Cap bytes compared with the
  A-2026-139 snapshots on .89. No new capture, no register write,
  .89 not opened. A-2026-139 through A-2026-148 were not edited.
```

Whether the three `0x63` bytes are one 24-bit value matching the reconstructed expression on all eleven nominal centers, and whether the `0x62` ramp matches the `.89` cap bytes.

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Exit-Kriterien

| # | Kriterium | Status |
|---|-----------|--------|
| 1 | `W_observed - W_expected` is 0 on CH1–CH11 from the original JSON | met, 11/11 |
| 2 | The expression is tied to a recorded code region, and not called an Espressif specification | met |
| 3 | `0x62` is kept out of that word, and a VCO name is used only if the cross-board slope holds | met. Slope is INSUFFICIENT DATA. No VCO claim |

## Results

Q1 YES. Q2 11/11, role INFERENCE. Q3 the ramp is FACT and the cap/VCO name is UNKNOWN. Q4 NO.
