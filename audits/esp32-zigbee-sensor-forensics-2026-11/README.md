# A-2026-132 — Zigbee Sensor Forensics / 802.15.4 Capture & Decode Architecture

```yaml
id: esp32-zigbee-sensor-forensics-2026-11
audit_id: A-2026-132
title: Zigbee Sensor Forensics / 802.15.4 Capture & Decode Architecture
project_id: esp32-esp-iq
started: 2026-11-30
ended: 2026-11-30
status: closed
profile: lab-tool
environment: desk
standard_version: "0.7.2"
related_audits:
  - esp32-zigbee-iq-feasibility-2026-11
  - esp32-rx-capability-2026-11
  - esp32-tx-capability-2026-11
  - esp32-iq-measurement-model-2026-11
  - esp32-iq-analyzer-2026-11
upstream_pins:
  kevonxt/Esp32ZigSniff: "02382694fd616e507922ed7955099788149be2f8"
  espressif/esp-zigbee-sdk: "3ee48e5c755c047a97a29de49df02e2fd3e6c930"
  espressif/esp-idf ot_rcp: "docs/master README (desk)"
```

## Verdict

**PARTIAL** (EXECUTED=YES · HARDWARE-EVIDENCE=unavailable for C6/H2)

**Recommended architecture: OPTION C**

```text
ESP32-C6/H2 802.15.4 sniffer → Host (Wireshark / Analyzer)
ESP-IQ (S3) optional parallel → Spectrum/IQ burst correlation
```

Do **not** implement Zigbee decode on ESP-IQ alone. Do **not** write a custom NWK/APS/ZCL stack — reuse Wireshark + existing sniffer/RCP paths.

Primary: [`REPORT.md`](REPORT.md) · [`REUSE-MATRIX.md`](REUSE-MATRIX.md) · [`claims.yaml`](claims.yaml)

## Lessons

- 802.15.4 common ≠ Thread ≠ Zigbee — keep layers separate.
- Passive sniff without keys ≠ full ZCL sensor values.
- S3 IQ visibility ≠ 802.15.4 MAC decode (A-129 REJECTED path).
