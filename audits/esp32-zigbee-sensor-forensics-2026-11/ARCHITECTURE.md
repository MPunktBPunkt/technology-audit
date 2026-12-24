# A-2026-132 Architecture Decision

**Decision: OPTION C**

```text
ESP32-C6/H2 802.15.4 sniffer  →  Host (Wireshark / Analyzer)
ESP-IQ (S3) optional          →  Spectrum / IQ burst correlation
```

| Option | Result |
|--------|--------|
| A ESP-IQ-only | **REJECTED** — no S3 15.4 radio; A-129 no PHY demod |
| B C6 frames into ESP-IQ firmware Zigbee decode | Inferior — duplicates Wireshark |
| **C** C6/H2 sniffer + Host + ESP-IQ optional RF | **SELECTED** |
| D Controlled Zigbee join via Zigbee SDK | Optional A-133 test-net only |

Evidence: `C-ZBF-001`…`C-ZBF-008`, `EVID-ZBF-*`. Hardware RX not measured (no board) → A-132 **PARTIAL**; A-133 executes the proof.
