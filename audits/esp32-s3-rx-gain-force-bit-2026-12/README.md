# A-2026-155 — force bit 23 is written and does not stay

```yaml
id: esp32-s3-rx-gain-force-bit-2026-12
audit_id: A-2026-155
title: phy_force_rx_gain(1, 0) sets bit 23 of 0x6001c02c and the bit does not remain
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
  - esp32-s3-rx-gain-force-2026-12
  - esp32-s3-phy-call-args-2026-12
note: >
  Serial control on one associated station, channel 11 held.
  Bit 23 follows argument 0 of phy_force_rx_gain and does not stay 1.
  AGC disable and CAP16 were not run. No store to blocks 0x62, 0x63,
  0x65, or 0x67 from this command. .89 was not flashed.
  A-2026-139 through A-2026-154 were not edited.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Exit-Kriterien

| # | Kriterium | Status |
|---|-----------|--------|
| 1 | A written bit 23 is not reported as a held gain or as an AGC bypass | met |
| 2 | The filter-code reading is not reported as a measured bandwidth | met |
