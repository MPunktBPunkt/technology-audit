# Evidence

| ID | Record | Status |
|----|--------|--------|
| EVID-162-RUN | ESP32.esp-capability `docs/evidence/2026-12-05-rx-frequency-calibration-88/` | `PLLPROBE product` and CAP16 across six RX labels on `.88` |

`.89` was not opened. `.88` remained ESP32.esp-iq `0.3.4`. The RTL-SDR tuner did not lock and was not used as a frequency reference. `zigbee.0` was started again afterwards and reported connected. The coordinator channel was not rewritten.
