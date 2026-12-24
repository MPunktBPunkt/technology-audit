# A-2026-153 — PHY call arguments for the channel word, the cap functions, and adctrig

```yaml
id: esp32-s3-phy-call-args-2026-12
audit_id: A-2026-153
title: Closed PHY call arguments for 0x63, 0x62, the AGC-named MMIO, and adctrig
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
  - esp32-s3-tune-trace-2026-12
  - esp32-s3-rf-register-decode-2026-12
  - esp32-s3-rf-word-cap-2026-12
  - esp32-raw-iq-modem-capture-2026-11
note: >
  Desk disassembly only. No board was opened and no register was written.
  A-2026-139 through A-2026-152 were not edited. The frequency formula
  and the 0.3.8 ELF note on write_rfpll_sdm stay as they were.
```

Call arguments in the closed S3 PHY, read from the archives. Not a new capture.

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Exit-Kriterien

| # | Kriterium | Status |
|---|-----------|--------|
| 1 | `write_rfpll_sdm` argument tuples recorded from IDF v5.5.5 `libphy.a` | met |
| 2 | `adctrig` use of `0x3fcd0000` distinguished from a pointer store | met |
| 3 | No register write and no new live capture | met |
