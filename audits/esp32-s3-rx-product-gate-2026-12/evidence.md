# Evidence

| ID | Record | Status |
|----|--------|--------|
| EVID-173-TREE | Desk read of three clean `main` trees on 2026-12-06 | No new capture and no flash |

Trees read, each `main` and level with `origin/main`:

- `ESP32.esp-iq` `dddd7aa5f07cbf71fb8a2f1bd4d8f46a168d87e1`, `FW_VERSION` 0.3.8, vendored esp-hub-base 1.12.0 at `82019757887ecc982de0af0debc51fc22c78f8c9`
- `technology-audit` `0e238c3c3132c759fd8db6d2bf9fd4af08a6c988`, through A-2026-172
- `ESP32.esp-capability` `ae7d2cb7eaa99bf44439fa08b2be7b6293dde441`, `FW_VERSION` 0.17.4

Code paths: `esp-iq/src/iq/EspSdrCaptureAdapter.cpp` `tune_rx` and `prepare_rx`, `esp-iq/src/iq/IqSerialLab.cpp`, `esp-iq/src/iq/IqModule.cpp` `handleApiCapture`, `esp-iq/src/iq/IqRemoteTcp.h`, `host/analyzer/trigger/conditions.py`. esp-capability `src/hw/RfDump.cpp` calls `set_chanfreq` for its own dump and is not the CAP16 product path.

Prior measurements stay in their own evidence files. This record does not repeat them and does not move `.88` off esp-iq 0.3.4 or `.89` off the restored esp-iq 0.3.8 image recorded in A-2026-172.
