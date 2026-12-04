# A-2026-147 — ESP32-S3 channel-correlated register bytes

```yaml
id: esp32-s3-rf-softap-channel-2026-12
audit_id: A-2026-147
title: ESP32-S3 register bytes across Wi-Fi channels 1–11 while associated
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
  - esp32-s3-rf-channel-sweep-2026-12
  - esp32-s3-wifi-csi-psram-2026-12
  - esp32-s3-tune-trace-2026-12
note: >
  .89 SoftAP, .88 STA, capability 0.12.0 git 8865666ebba0, IDF v5.5.5.
  Channels 1, 6, and 11 twice and channels 2–5 and 7–10 once, HT20,
  one BSSID, association held. Read-only. Channel 12 was rejected.
  A-2026-139 through A-2026-146 were not reused. .88 restored to
  esp-iq 0.3.4 and .89 to esp-iq 0.3.8.
```

Which of the 28 already-read register bytes follow the configured Wi-Fi channel when association, BSSID, and bandwidth stay constant.

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Scope

- In scope: `.88` MAC `68:b6:b3:29:33:9c` as the station, `.89` MAC `68:b6:b3:2b:c5:68` as the SoftAP, public `esp_wifi_set_channel` on the AP, and the register addresses already read in A-2026-146.
- Out of scope: register writes, PLL tuning, `esp_wifi_set_country`, STA `esp_wifi_set_channel`, and channels 12 and 13 after the API rejected channel 12.

## Exit-Kriterien

| # | Kriterium | Status |
|---|-----------|--------|
| 1 | Channels 1, 6, and 11 measured twice while associated, HT20, with traffic, same BSSID | met |
| 2 | A byte that differs across those three channels and matches on the repeat | met. Five bytes |
| 3 | No register write | met |

## Results

Five bytes followed the channel. Twenty-three, including the four digital BBPLL bytes, did not. Channel 12 returned `ESP_ERR_INVALID_ARG` and channel 13 was not sent. Field meaning stays UNKNOWN. CSI in the same windows shows the PHY was receiving. That is IQ stage 1.
