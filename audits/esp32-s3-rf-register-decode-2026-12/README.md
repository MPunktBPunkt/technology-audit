# A-2026-148 — ESP32-S3 channel-byte decode

```yaml
id: esp32-s3-rf-register-decode-2026-12
audit_id: A-2026-148
title: ESP32-S3 decode of the five channel-dependent register bytes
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
  - esp32-s3-rf-softap-channel-2026-12
  - esp32-s3-rf-channel-sweep-2026-12
  - esp32-s3-rf-observability-2026-12
  - esp32-s3-rfpll-basics-vco-2026-12
note: >
  Desk check of the A-2026-147 bytes against IDF 5.5.5 headers and the
  truncating expression already recorded in A-2026-136. No new capture.
  No register write. .89 was not opened. A-2026-139 through A-2026-147
  were not reused.
```

Whether `0x62:01`, `0x62:05`, `0x63:03`, `0x63:04`, and `0x63:05` are a named synthesizer field, and whether a formula of the nominal channel center reproduces them.

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Scope

- In scope: the eleven-channel series in A-2026-147, the IDF 5.5.5 headers in Arduino-ESP32 3.3.11, and symbol names in `libphy.a` and `libnet80211.a`.
- Out of scope: disassembly of `phy_rfpll.o`, register writes, a new channel sweep, and any change to `.89`.

## Exit-Kriterien

| # | Kriterium | Status |
|---|-----------|--------|
| 1 | The five series are taken from the A-2026-147 JSON, not from a summary | met |
| 2 | A header name for each address, or an explicit absence | met. No macro for these addresses |
| 3 | Any formula is marked INFERENCE unless a header states it | met |

## Results

The three `0x63` bytes equal the truncating expression on all 11 nominal centers. That expression is still not an Espressif specification. `0x62:01` and `0x62:05` match a ceiling expression fit to this series, and no header names them. RF synthesis semantics for these five bytes: PARTIAL.
