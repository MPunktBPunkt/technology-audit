# Evidence

| ID | Record | Status |
|----|--------|--------|
| EVID-168-RUN | ESP32.esp-capability `docs/evidence/2026-12-05-rx-detection-threshold-88-89/` | 21:16:38Z to 23:11:51Z. `.89` restored to esp-iq 0.3.8 |

The boards were a few centimetres apart. WLAN channel 11 and Zigbee channel 11 stayed up. The ON/OFF sequence was saved before the first `START`. Detectors did not receive the label.

A-2026-166 is a working relative complex OTA IQ path from `.89` to `.88`. A-2026-168 uses that path as a controlled tone and scores the existing host detectors. The measurements do not assign an absolute RF frequency, an absolute TX power, or a dBm threshold.
