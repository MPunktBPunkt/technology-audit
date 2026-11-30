# Zigbee security vs passive sniff (desk)

## FACT (standard model + Wireshark practice)

- Zigbee NWK/APS payloads on production networks are typically encrypted with network and/or link keys.
- Wireshark Zigbee dissectors decrypt only when keys are configured (preferences / key hash).
- Passive sniffer **without keys** does **not** equal full ZCL attribute / sensor-value recovery.

## Visible without keys (expected)

- IEEE 802.15.4 MHR: frame type, addressing, PAN ID, sequence.
- Often NWK header fields depending on security level / aux headers.
- Encrypted payload bytes remain opaque.
- RF metadata from sniffer: channel, RSSI, LQI, timestamps.

## Paths to full sensor value

1. Obtain network key (authorized test network / TC export) → Wireshark decrypt.
2. Join/create controlled test network with known keys (Zigbee SDK / commercial coordinator).
3. Manufacturer plaintext quirks — **UNKNOWN** until A-133 DUT.

## Separation

PHY/MAC capture capability (C6/H2) is independent of APS/ZCL content capability (keys + decoder).
