# A-2026-132 Report — Zigbee Sensor Forensics / 802.15.4 Capture & Decode Architecture

```yaml
audit_id: A-2026-132
status: PARTIAL
executed: YES
date: 2026-11-30
hardware_evidence: unavailable  # no ESP32-C6/H2 in lab this session
software_evidence: available
```

## 1. Status

PARTIAL — Desk/repo forensics + host Wireshark protocol inventory complete; **no** C6/H2 sniffer flash/RX lab (board absent). Architecture decision is evidence-backed for software paths; A-133 requires hardware listed in §14.

## 2. Central question

> What is the technically sound way to investigate a real Zigbee sensor with our ESP-IQ infrastructure?

**Answer (OPTION C):** Use **ESP32-C6 or ESP32-H2** as a native **802.15.4 promiscuous sniffer** exporting raw MAC frames to the **host**, decode Zigbee layers with **Wireshark** (keys when available), and use **ESP-IQ optionally** as a parallel RF/IQ forensic view correlated by channel/time — not as the primary decoder.

## 3. Existing SoT (cited, not re-minted)

| Source | Relevant |
|--------|----------|
| A-2026-127 | Trusted analysis span ±5 MHz; 802.15.4 ~2 MHz occupancy fits (A-129 INFERENCE) |
| A-2026-128 | Programmable narrowband IQ burst TX — not Zigbee stack |
| A-2026-129 | PHY-feasible software O-QPSK; **REJECTED** ESP-IQ Zigbee auto-capability; no RF PHY demod |
| A-2026-131 | Analyzer must not present Zigbee as proven capability |

## 4. Layer map (must not collapse)

```text
RF  →  IEEE 802.15.4 PHY  →  MAC  →  Zigbee NWK  →  APS  →  ZDO/ZCL  →  Cluster  →  Attribute  →  Sensor value
```

| Layer | ESP-IQ today | C6/H2 sniffer | Host Wireshark |
|-------|--------------|---------------|----------------|
| RF / IQ spectrum | FACT (CAP16) | native radio (documented) | n/a |
| 802.15.4 PHY demod | UNKNOWN / not demonstrated (A-129) | HW radio FACT (SoC) | n/a |
| 802.15.4 MAC frames | no | FACT in Esp32ZigSniff code path | FACT dissectors (`wpan`) |
| Zigbee NWK/APS/ZCL | no | transport only | FACT dissectors (`zbee_*`) |
| Sensor attribute | no | no | FACT if plaintext + cluster known |

## 5. Repository forensics

### 5.1 Espressif / ESP-IDF

| Item | Finding | Epistemic |
|------|---------|-----------|
| ESP32-S3 | No 802.15.4 radio | FACT (Espressif SoC matrix; Zephyr blog) |
| ESP32-C6 / H2 | Have IEEE 802.15.4 radio | FACT (IDF ot_rcp supported targets) |
| `esp_ieee802154` | Used by Esp32ZigSniff for promiscuous RX | FACT code |
| `examples/openthread/ot_rcp` | RCP for Thread BR **or** Thread sniffer (pyspinel); targets include C6/H2 | FACT upstream README |
| ESP Zigbee SDK | Full Zigbee stack examples (HA sensors, gateway); gateway pairs Wi-Fi SoC + H2/C6 `ot_rcp` | FACT docs/examples |
| Zigbee SDK as sniffer | Docs point to **ot_rcp + pyspinel + Wireshark** for 802.15.4 sniffing — not a separate Zigbee sniffer app | FACT docs |

### 5.2 OpenThread

| Item | Finding |
|------|---------|
| RCP / Spinel | Host↔radio; pyspinel sniffer → pcap → Wireshark |
| Scope | **802.15.4 common radio** path reused for Thread sniffer; Thread keys ≠ Zigbee keys |
| Reuse for us | REFERENCE / REUSE-WITH-ADAPTATION as alternate sniffer firmware to Esp32ZigSniff |

### 5.3 Esp32ZigSniff (`kevonxt/Esp32ZigSniff` @ `0238269`)

| Field | Value |
|-------|-------|
| Hardware | **ESP32-C6** |
| License | **MIT** (verified `LICENSE`) |
| Stack | ESP-IDF `esp_ieee802154` promiscuous — **no** ZBOSS/Zigbee stack required |
| Export | Binary `ZS` records (ch, RSSI, LQI, timestamp_us, PSDU) |
| Host | Python extcap → IEEE 802.15.4 TAP PCAP → Wireshark |
| Channels | 11–26, fixed or hop |
| Reuse class | **REUSE-DIRECT** (preferred sniffer starting point) or REUSE-WITH-ADAPTATION for Analyzer ingest |

### 5.4 Zephyr IEEE802.15.4 sniffer (Espressif blog 2026-11)

Promiscuous raw-mode + extcap on H2/C6/C5. **REFERENCE-ONLY** unless we adopt Zephyr (extra toolchain cost).

### 5.5 Wireshark / tshark (lab host)

Verified present protocols include: `wpan`, `wpan-tap`, Zigbee NWK/APS/ZCL including **Basic, OnOff, Power Config, Temperature Meas., Rel. Humidity Meas., Illuminance Meas., Occupancy Sensing, Electrical Measurement, IAS Zone**.

**REUSE-DIRECT** for decode — do not reimplement ZCL.

## 6. Security

| Question | Answer | Status |
|----------|--------|--------|
| Can passive sniffer decode full Zigbee APS/ZCL without keys? | **No** for encrypted networks | FACT (Zigbee security model; Wireshark key prefs) |
| What remains visible without keys? | 802.15.4 MHR (addresses, PAN, frame type), often NWK headers depending on security level; encrypted payloads opaque | INFERENCE / standard |
| Full sensor attribute decode requires? | Network key and/or link keys in Wireshark (or joining a controlled test network / Trust Center) | FACT practice |
| Install code / TC | Needed for joining own test network — separate from passive sniff | FACT |

**Separation:** PHY/MAC sniff capability ≠ ZCL content capability.

## 7. ESP-IQ role

From A-127…131 + A-129:

| Capability | Fit for Zigbee sensor forensics |
|------------|----------------------------------|
| Raw IQ / Spectrum / Waterfall | Optional: see energy on channel near LO within ±5 MHz trusted |
| 802.15.4 MAC decode | **Not** demonstrated — REJECTED as primary path |
| Replay IQ | Research only; not Zigbee interop |
| Correlation | Valuable later: same event = IQ burst + sniffer frame (shared channel + timestamp) |

ESP-IQ alone as Zigbee sensor path: **REJECTED** (OPTION A).

## 8. Architecture variants

| Option | Feasibility | Effort | Risk | Verdict |
|--------|-------------|--------|------|---------|
| **A** ESP-IQ-only 15.4 RX+Zigbee | Low (no S3 15.4 radio; no demod FACT) | Very high | High | **REJECT** |
| **B** C6/H2 frames → ESP-IQ firmware decode | Medium | High (duplicate Wireshark) | Med | Inferior to C |
| **C** C6/H2 sniffer → Host Wireshark/Analyzer; ESP-IQ optional RF | High (software proven) | Low–med | Low | **RECOMMENDED** |
| **D** C6 Zigbee SDK join as peer | High for controlled net | Med | Security/joining | Optional for A-133 test net, not passive forensics |

### Recommended (OPTION C) diagram

```text
                 ┌───────────────┐
                 │  Zigbee sensor│
                 └───────┬───────┘
                         │ 802.15.4 RF
              ┌──────────┴──────────┐
              ▼                     ▼
        ESP32-C6/H2              ESP-IQ S3
        native 15.4 sniff        CAP16 IQ (optional)
              │                     │
              ▼                     ▼
        ZS / Spinel PCAP       Spectrum/IQ burst
              │                     │
              └──────────┬──────────┘
                         ▼
              Host: Wireshark + Analyzer
              (shared channel + time metadata)
```

## 9. Sensor capture workflow (evidence-based)

| Step | OSS solution | ESP-IQ | C6/H2 | Host | Own code? |
|------|--------------|--------|-------|------|-----------|
| 1 Identify sensor | label/manual | — | — | notes | minimal |
| 2 Find channel | sniffer hop / `lock busiest` | energy scan optional | Y | Wireshark | no |
| 3 RF activity | — | Spectrum FACT | RSSI counters | — | no |
| 4 Capture 15.4 | Esp32ZigSniff / ot_rcp | no | Y | pcap | no |
| 5 MAC decode | Wireshark wpan | no | — | Y | no |
| 6–8 NWK/APS/ZCL | Wireshark zbee_* | no | — | Y | no |
| 9–11 Cluster/attr/value | Wireshark ZCL + keys | no | — | Y | only mfr-specific UNKNOWN |
| 12 IQ correlate | — | Y optional | — | join meta | small glue |
| 13–14 Store/replay | pcap + IQCAP | IQCAP | — | Y | meta schema |

## 10. Reuse matrix

See [`REUSE-MATRIX.md`](REUSE-MATRIX.md).

## 11. Claims

See `claims.yaml` (`C-ZBF-*`).

## 12. Architecture decision

**OPTION C** — C6/H2 Sniffer + Host Analyzer/Wireshark, ESP-IQ optional for RF/IQ forensic view.

Reasons:

1. S3 has no 802.15.4 radio (FACT).
2. Esp32ZigSniff (MIT) + IDF `esp_ieee802154` already implements promiscuous MAC export (FACT code).
3. Wireshark already implements Zigbee dissectors including sensor ZCL clusters (FACT host).
4. A-129 rejected ESP-IQ-as-Zigbee; A-131 forbids presenting Zigbee as Analyzer capability until proven.
5. Dual-path correlation is the unique ESP-IQ value-add — not reinventing ZCL.

## 13. A-133 prerequisites (Real Zigbee Sensor Capture Proof)

### Hardware

| Item | Requirement |
|------|-------------|
| ESP32-C6-DevKitC **or** ESP32-H2-DevKit | Mandatory sniffer |
| USB cable (native USB Serial/JTAG) | Mandatory |
| ESP-IQ `.88` (optional) | For RF/IQ correlation |
| ≥1 Zigbee sensor (temp/humidity preferred) | Mandatory DUT |
| Optional: Zigbee coordinator / known network keys | For full ZCL plaintext |

### Firmware

- Primary: **Esp32ZigSniff** on C6 (pin `0238269` or newer), **or**
- Alternate: **esp-idf `ot_rcp`** + host **pyspinel** sniffer

### Host software

- Wireshark 4.x / tshark with Zigbee decrypt keys configured if available
- Esp32ZigSniff extcap **or** OpenThread pyspinel extcap
- Optional: ESP-IQ SerialLab/IQTX + Analyzer for parallel IQ

### Ideal sensor

Battery temp/humidity or occupancy using standard ZCL clusters (Wireshark already has Rel. Humidity / Temperature / Occupancy dissectors). Avoid unknown mfr-only clusters for first proof.

### Capture set

- pcap with IEEE 802.15.4 TAP (channel, RSSI, LQI)
- notes: channel, sensor ID, distance, keys used (yes/no)
- optional: simultaneous CAP16 IQCAP on same channel MHz

### Success criteria (A-133)

```text
[ ] 802.15.4 frames captured on C6/H2 (MAC valid in Wireshark)
[ ] Channel identified and stable
[ ] Zigbee NWK and/or APS visible (headers at minimum)
[ ] If keys available: ZCL cluster + attribute + sensor value decoded
[ ] If no keys: document visible vs encrypted layers explicitly
[ ] Optional PASS+: same RF event visible as ESP-IQ spectrum/IQ energy
```

## 14. Limitations

- No C6/H2 board in this lab session → sniffer RX not MEASURED here.
- Manufacturer-specific ZCL remains UNKNOWN until real DUT.
- Thread sniffer path ≠ Zigbee key material.

## 15. Next dependency

**A-2026-134 — Real Zigbee Sensor Capture Proof** (hardware-gated).

Note: **A-2026-133** was assigned to Phase-17B RF/IQ Characterization
(`esp32-rf-iq-characterization-2026-11`), not Zigbee capture proof.
