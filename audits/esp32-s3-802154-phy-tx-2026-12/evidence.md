# Evidence

| ID | Record | Status |
|----|--------|--------|
| EVID-170-RUN | ESP32.esp-capability `docs/evidence/2026-12-06-802154-phy-tx-slzb06/` | 00:41:40Z to 00:43:24Z. `.89` flashed with the existing NCO IQ TX image and restored to esp-iq 0.3.8. `.88` stayed esp-iq 0.3.4. |

Eleven commanded CAP16 windows, six with a valid CRC. Five `ERR incomplete` replies are not spectra. WLAN on `.88` was channel 11 at 2462 MHz. The SLZB NIB was channel 11 before and after a temporary Inter-PAN listen on channel 15. `zigbee.0.info.connection` was true after the coordinator was enabled again.

The on-air buffer is one looped ACK, not a MAC data frame. The 16128-word loader cannot hold a 9-byte PSDU at 20 samples per chip.
