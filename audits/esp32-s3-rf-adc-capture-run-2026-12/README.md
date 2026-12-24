# A-2026-152 — ESP32-S3 256-word dump ran; the buffer is not an ADC stream

```yaml
id: esp32-s3-rf-adc-capture-run-2026-12
audit_id: A-2026-152
title: ESP32-S3 existing 256-word dump completed three times; buffer texture did not
project_id: esp32-esp-iq
started: 2026-12-05
ended: 2026-12-05
status: evidence
profile: lab-tool
environment: desk
standard_version: "0.7.2"
product_repo: ESP32.esp-capability
technologies:
  - esp32-s3-silicon
related_audits:
  - esp32-s3-rf-adc-capture-2026-12
  - esp32-s3-rfpll-source-forensics-2026-12
  - esp32-rx-capability-2026-11
note: >
  Three CAP1 runs on .88 while associated on channel 11. The product
  prepare_rx path 0 and dump_once of 256 words at rate code 0. .89 was
  not opened. A-2026-139 through A-2026-151 were not edited.
```

Whether the already identified dump sequence completes on `.88`, and whether the resulting SRAM words are an RF ADC sample stream.

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Exit-Kriterien

| # | Kriterium | Status |
|---|-----------|--------|
| 1 | The existing 256-word sequence was executed and the done bit was read | met |
| 2 | The words are not promoted to an RF ADC sample stream | met |
