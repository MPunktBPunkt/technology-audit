# A-2026-154 — RX-gain force wrote one byte; the physical effect was not measured

```yaml
id: esp32-s3-rx-gain-force-2026-12
audit_id: A-2026-154
title: phy_force_rx_gain(0, 0) changed bits 31:24 of 0x6001c02c; RSSI and CSI did not show a gain step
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
  - esp32-s3-phy-call-args-2026-12
  - esp32-s3-tune-trace-2026-12
note: >
  One associated station, channel 11 held. phy_force_rx_gain(0, 0) ran.
  phy_force_rx_gain(1, 0) was sent and no sample of that state was read.
  AGC disable was not called. .89 was not opened. A-2026-139 through
  A-2026-153 were not edited.
```

The closed wrapper and the ROM body, then the one pair that completed on `.88`.

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Exit-Kriterien

| # | Kriterium | Status |
|---|-----------|--------|
| 1 | The ROM write of `rom_rx_gain_force` is recorded separately from a board effect | met |
| 2 | A completed force call is not reported as a physical gain or a calibration | met |
