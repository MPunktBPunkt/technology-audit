# A-2026-150 — ESP32-S3 CSI is the public sample point

```yaml
id: esp32-s3-rf-adc-phy-path-2026-12
audit_id: A-2026-150
title: ESP32-S3 CSI callbacks follow unicast frames; no public RX ADC buffer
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
  - esp32-s3-wifi-csi-psram-2026-12
  - esp32-s3-rf-observability-2026-12
  - esp32-s3-rf-softap-channel-2026-12
  - esp32-s3-rf-word-cap-2026-12
  - esp32-s3-rfpll-basics-vco-2026-12
note: >
  STA CSI on .88, SoftAP on .89, HT20. Beacon-only windows produced no
  CSI callbacks. Unicast UDP from the AP produced them. IDF 5.5.5 headers
  and the named libphy/libpp symbols inspected here do not expose a Wi-Fi
  RX ADC or raw I/Q buffer. No register write. A-2026-139 through
  A-2026-149 were not edited.
```

Whether a path closer than CSI exists in the public IDF 5.5.5 tree, and which frames produced CSI callbacks on the controlled SoftAP.

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Exit-Kriterien

| # | Kriterium | Status |
|---|-----------|--------|
| 1 | A new measured boundary between beacon-only and unicast CSI | met |
| 2 | No public RX ADC or raw I/Q buffer in the inspected tree | met |
| 3 | ADC parameters left UNKNOWN rather than derived from CSI | met |
| 4 | Prior frequency-word and ramp claims not restated as new facts | met |
