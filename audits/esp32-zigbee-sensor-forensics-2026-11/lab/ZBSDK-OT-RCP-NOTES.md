# Espressif Zigbee SDK / ot_rcp notes (desk)

## esp-zigbee-sdk @ `3ee48e5c755c047a97a29de49df02e2fd3e6c930`

- License: Apache-2.0 (`LICENSE` verified).
- `examples/README.md` / `examples/zigbee_gateway/README.md`: Zigbee gateway on Wi-Fi SoC pairs with **ESP32-H2 or ESP32-C6** running ESP-IDF **`ot_rcp`** for 802.15.4 radio.
- Role for A-132: device/gateway stack **REFERENCE**; not preferred primary **passive sniffer** (prefer Esp32ZigSniff MIT or ot_rcp+pyspinel Thread/802.15.4 sniffer path).

## ot_rcp (ESP-IDF)

- Path: `examples/openthread/ot_rcp` (upstream GitHub).
- Supported 802.15.4 SoCs include ESP32-C6 / ESP32-H2 (IDF docs / REPO-INVENTORY).
- Host Thread sniffer: OpenThread **pyspinel** → pcap → Wireshark.
- Separation: **802.15.4 common radio** ≠ Thread security ≠ Zigbee security.
