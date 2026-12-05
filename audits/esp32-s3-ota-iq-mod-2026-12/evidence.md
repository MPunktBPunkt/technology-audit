# Evidence

| ID | Record | Status |
|----|--------|--------|
| EVID-166-RUN | ESP32.esp-capability `docs/evidence/2026-12-05-ota-iq-mod-88-89/` | One OTA ladder, 17:22:59Z to 17:28:04Z. `.89` restored to esp-iq 0.3.8 |

The boards were a few centimetres apart, with no RF cable. WLAN channel 11 and Zigbee channel 11 were left as configured.

EVM in the claims is

```
EVM_rms = sqrt(mean(|r - s|^2)) / sqrt(mean(|s|^2))
```

after mean removal, derotation by the T0 peak and one M-th-power residual, integrate-and-dump timing, and the known-sequence shift and phase. `s` and `r` are both unit-RMS. SER is the nearest catalog point. BER uses the map written in the evidence README.
