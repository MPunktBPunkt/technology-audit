# A-2026-146 — ESP32-S3 associated register hold

```yaml
id: esp32-s3-rf-channel-sweep-2026-12
audit_id: A-2026-146
title: ESP32-S3 associated RF register hold on channel 11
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
  - esp32-s3-rf-observability-2026-12
  - esp32-s3-tune-trace-2026-12
note: >
  Two associated snapshots on .88, capability 0.11.0 git 59bf7b7e9bfa,
  IDF v5.5.5. The station channel was not changed. The access point
  stayed on channel 11 with automatic selection still enabled.
  No register write. A-2026-139 through A-2026-145 were not reused.
  .89 was not opened. The board was restored to esp-iq 0.3.4.
```

Whether the known readable bytes stay put across two associated holds on one channel, including nine addresses that had not yet been read on this station.

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Scope

- In scope: one board, MAC `68:b6:b3:29:33:9c`, the existing association on channel 11, and the register addresses already read in earlier audits.
- Out of scope: `esp_wifi_set_channel`, access-point channel changes, register writes, PLL tuning, TX tests, and `.89`.

## Exit-Kriterien

| # | Kriterium | Status |
|---|-----------|--------|
| 1 | Two associated holds on the same channel read the same bytes | met |
| 2 | A channel sweep at constant association | not met. The STA API drops the association, and the access point was left unchanged |
| 3 | No register write | met |

## Results

The twenty-eight bytes matched across both holds. No byte is marked channel-correlated, because only channel 11 was measured.
