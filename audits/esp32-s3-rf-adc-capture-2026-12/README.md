# A-2026-151 — ESP32-S3 dump addresses read idle, capture not run

```yaml
id: esp32-s3-rf-adc-capture-2026-12
audit_id: A-2026-151
title: ESP32-S3 dump-control addresses read zero while associated; capture not executed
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
  - esp32-s3-rf-word-cap-2026-12
  - esp32-s3-rf-adc-phy-path-2026-12
  - esp32-rx-capability-2026-11
  - esp32-s3-rfpll-source-forensics-2026-12
note: >
  Read-only peeks on .88 during ordinary STA association. No write to
  0x60033d5c, 0x60033d90, or 0x600c101c. .89 was not opened.
  A-2026-139 through A-2026-150 were not edited.
```

Whether the undocumented dump path can be observed without arming it.

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Exit-Kriterien

| # | Kriterium | Status |
|---|-----------|--------|
| 1 | Idle values of the three addresses recorded while associated | met |
| 2 | Capture sequence not executed, because it writes those addresses | met |
| 3 | Four SRAM words not promoted to ADC samples | met |
