# Evidence

| ID | Record | Status |
|----|--------|--------|
| EVID-172-RUN | ESP32.esp-capability `docs/evidence/2026-12-06-trigger-qam-characterization/` | 10:22:45Z to 11:52:47Z. `.89` restored to esp-iq 0.3.8. `.88` stayed esp-iq 0.3.4. |

The boards were a few centimetres apart. WLAN stayed on channel 11 at 2462 MHz. Zigbee stayed on channel 11, PAN 5706, and the coordinator connection was true after the restore.

The ON and OFF labels were assigned before each capture. The detectors did not receive the label. Incomplete CAP16 payloads were excluded and were not counted as misses. The ±40 kHz carrier span is recorded. The plotted 16-QAM window used the wide fourth-power estimate, which landed on the same bin.
