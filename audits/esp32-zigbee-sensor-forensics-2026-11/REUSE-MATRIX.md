# A-2026-132 Reuse Matrix

Licenses verified against cloned upstream or installed host packages where noted. Unverified → UNKNOWN.

| Component | Source Repo | License | Reuse | Adaptation | ESP-IQ relevance | C6/H2 relevance |
|-----------|-------------|---------|-------|------------|------------------|-----------------|
| 802.15.4 RX (HW radio) | Espressif SoC / ESP-IDF `esp_ieee802154` | Apache-2.0 (IDF) | REUSE-DIRECT via IDF API | Channel/promiscuous config | None (S3 no radio) | Primary |
| Raw frame PSDU | `kevonxt/Esp32ZigSniff` @0238269 | MIT | REUSE-DIRECT | Optional Analyzer binary ingest | None | Primary |
| Sniffer + channel hop | Esp32ZigSniff | MIT | REUSE-DIRECT | Lock/hop UX | Optional energy assist | Primary |
| RCP / Spinel sniffer | `espressif/esp-idf` `examples/openthread/ot_rcp` + OpenThread pyspinel | Apache-2.0 (IDF); pyspinel BSD-3-Clause (OpenThread) | REUSE-WITH-ADAPTATION | Host pipeline to Analyzer | None | Alternate firmware |
| Wireshark 802.15.4 | Wireshark `wpan` / `wpan-tap` | GPL-2.0-or-later | REUSE-DIRECT | none | None | Host decode |
| Zigbee NWK | Wireshark `zbee_nwk` | GPL-2.0-or-later | REUSE-DIRECT | none | None | Host decode |
| APS | Wireshark `zbee_aps` | GPL-2.0-or-later | REUSE-DIRECT | none | None | Host decode |
| ZCL (incl. sensor clusters) | Wireshark `zbee_zcl*` | GPL-2.0-or-later | REUSE-DIRECT | mfr extensions only if needed | None | Host decode |
| Sensor decoding | Wireshark ZCL + keys | GPL-2.0-or-later | REUSE-DIRECT | mfr-specific UNKNOWN | None | Host |
| Security (keys / decrypt) | Wireshark Zigbee prefs + controlled TC | GPL-2.0-or-later | REUSE-DIRECT | key management process | None | Host / lab ops |
| Zigbee stack (join/device) | `espressif/esp-zigbee-sdk` @3ee48e5 | Apache-2.0 | REFERENCE / optional A-133 test net | Do not use as sniffer | None | Coordinator/device role |
| Zephyr 15.4 sniffer | Zephyr + Espressif blog | Apache-2.0 | REFERENCE-ONLY | High toolchain cost | None | Alternate |
| RF / IQ / Spectrum | ESP-IQ CAP16 (own) | project | OWN | A-133 correlation glue | Primary optional path | None |
| O-QPSK software demod | A-129 desk model | — | REFERENCE | Not primary decode path | Research only | None |

## Reuse classes used

- **REUSE-DIRECT** — integrate as-is or thin glue
- **REUSE-WITH-ADAPTATION** — keep core, adapt transport/UI
- **REFERENCE-ONLY** — learn from; do not pull in yet
- **OWN** — our hardware/firmware

## What we should reuse for ESP-IQ ecosystem

1. **C6/H2 + Esp32ZigSniff (MIT)** for frames.
2. **Wireshark** for all Zigbee layers above MAC.
3. **ESP-IQ** only for RF/IQ correlation metadata (channel, time, burst).
4. **Do not** fork Zigbee SDK into Analyzer for decode.
5. **Do not** implement custom ZCL on S3.
