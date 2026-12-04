# A-2026-145 — ESP32-S3 RF observability

```yaml
id: esp32-s3-rf-observability-2026-12
audit_id: A-2026-145
title: ESP32-S3 RF observability and GPIO-matrix pad levels
project_id: esp32-esp-iq
started: 2026-12-04
ended: 2026-12-04
status: evidence
profile: lab-tool
environment: lab
standard_version: "0.7.2"
product_repo: ESP32.esp-capability
technologies:
  - esp32-s3-silicon
related_audits:
  - esp32-s3-wifi-csi-psram-2026-12
  - esp32-s3-rfpll-basics-vco-2026-12
note: >
  Second-boot CSI and a read-only register image on .88, plus GPIO4
  samples of named matrix indices. Capability 0.10.0 git 8314f937b880,
  IDF v5.5.5. No transmit and no register write. The board was restored
  to esp-iq 0.3.4. A-2026-139 through A-2026-144 were not reused.
  .89 was not opened.
```

Whether the associated register image from A-2026-144 returns on a later boot, and whether named GPIO-matrix indices drive a pad. A pad level is not a PHY sample.

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Scope

- In scope: one board, MAC `68:b6:b3:29:33:9c`, the same associated station, the same nineteen read-only bytes, and GPIO4 samples of indices 34, 35, 245, 246, 248, and 250.
- Out of scope: register writes, channel changes, PLL tuning, TX, promiscuous mode, CAP16, BLE on air, and any change to `.89`.

## Exit-Kriterien

| # | Kriterium | Status |
|---|-----------|--------|
| 1 | The associated CSI hold stores every callback | met |
| 2 | The nineteen associated bytes match A-2026-144 on a later boot | met |
| 3 | GPIO4 is released after the matrix sample | met |
| 4 | A pad level is not described as a PHY ADC sample | met |
