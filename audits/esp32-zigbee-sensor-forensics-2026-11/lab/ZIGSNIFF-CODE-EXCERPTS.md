# Esp32ZigSniff code evidence (desk)

Upstream: `kevonxt/Esp32ZigSniff` @ `02382694fd616e507922ed7955099788149be2f8`  
License: MIT (`LICENSE` header verified 2026-11-30)

## Promiscuous enable (`main/sniffer.c`)

```c
ESP_ERROR_CHECK(esp_ieee802154_enable());
ESP_ERROR_CHECK(esp_ieee802154_set_promiscuous(true));
ESP_ERROR_CHECK(esp_ieee802154_set_rx_when_idle(true));
ESP_ERROR_CHECK(esp_ieee802154_set_channel(FIRST_ZB_CHANNEL));
ESP_ERROR_CHECK(esp_ieee802154_receive());
```

RX callback: `esp_ieee802154_receive_done` enqueues frames; RSSI/LQI taken from driver-replaced FCS trailer then stripped before ZS export (`sniff_protocol.h`).

## Host path

- `tools/esp32c6_zigsniff/extcap_esp32c6_zigsniff.py` — Wireshark extcap, builds IEEE 802.15.4 TAP (channel/RSSI/LQI TLVs) around PSDU.
- Channels 11–26; fixed or hop; binary `ZS` serial protocol.

## Epistemic note

This is **SOFTWARE-EVIDENCE** from upstream source. Lab flash/RX on our C6 was **not** performed (board absent — `HW-PROBE.json`).
