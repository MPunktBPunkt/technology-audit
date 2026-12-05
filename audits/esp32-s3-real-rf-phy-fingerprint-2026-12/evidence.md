# Evidence

| ID | Record | Status |
|----|--------|--------|
| EVID-169-RUN | ESP32.esp-capability `docs/evidence/2026-12-05-real-rf-phy-fingerprint-88/` | 23:16:06Z to 23:45:42Z. `.88` stayed esp-iq 0.3.4. `.89` was not opened. |

348 commanded CAP16 windows, 332 with a valid CRC. WLAN on `.88` stayed channel 11 at 2462 MHz. The SLZB NIB was channel 11, PAN 5706. The coordinator was disabled for 12 windows at label 2405 and then enabled again. `zigbee.0.info.connection` was true afterwards. No classifier was applied.

A-2026-163 rejected a full-window bandwidth as a WLAN signature. A-2026-164 separated the folded 2400 MHz line from ±Fs/4 and ±Fs/2. This run uses those rules and does not treat either line as a protocol.
