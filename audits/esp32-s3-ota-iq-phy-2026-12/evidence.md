# Evidence

| ID | Record | Status |
|----|--------|--------|
| EVID-167-RUN | ESP32.esp-capability `docs/evidence/2026-12-05-ota-iq-phy-88-89/` | One ladder, 17:55:29Z to 18:12:08Z. `.89` restored to esp-iq 0.3.8 |

The boards were a few centimetres apart. WLAN channel 11 and Zigbee channel 11 stayed up.

A point is stable when two ON windows have EVM at or under the A-2026-166 limit and SER at or under 0.02, and the median ON RMS is at least twice the median OFF RMS. EVM uses the A-2026-166 definition after the ±40 kHz M-power correction and the known-sequence alignment.

A-2026-166 is a working relative complex OTA IQ path from `.89` to `.88`. A-2026-167 measures the limits of that path. The measurements do not assign an absolute RF frequency or an absolute TX power.
