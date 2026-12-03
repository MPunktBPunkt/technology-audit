# A-2026-135 Evidence

Desk reads, 2026-12-03. No new capture.

| ID | Pointer | Notes |
|----|---------|-------|
| EVID-S3PLL-ESPSDR | `audits/esp32-iq-capture-2026-11/desk/esp-sdr` @ `3ab3b65bb62f2d9427ee33c2c3b627427e729294` | S3 `receiver.c`, `rx_lo.h`, `rx_recalibration.c`, `rx_bandwidth.h`, `burst_capture.h`, `ring_capture.c` |
| EVID-S3PLL-ESPDR | https://github.com/h0m3us3r/eSpDR @ `f279bf823eee41796dfd1ac21f13e1ed9b418c82` | `lo_plan.h`, `radio.c` `tune_pll`, `board.h`, `tests/lo_plan_test.c` |
| EVID-S3PLL-PROVENANCE | https://github.com/ESPARGOS/esp-sdr/commit/9cfc5e0fbf37aeefaf12e1614864173e245df4fa | 2026-10-02, "Add 5/6 LO tuning, thanks to h0m3us3r’s eSpDR". Introduces `rx_lo.h`. |
| EVID-S3PLL-ESPIQ | `esp-iq/src/iq/EspSdrCaptureAdapter.cpp`, `IqCaptureTypes.h` | Product `prepare_rx` / `dump_once`. Pin string `3ab3b65`. |
| EVID-S3PLL-TXTREE | https://github.com/whstudio123/esp32-iq-tx @ `cf88cb6ab367c9db44d5af81d85923cfc883751e` | S3 `iq_backend_start`. Lab harness `esp-iq/lab/nco_iq_tx_idf/main/nco_iq_tx_main.c`. |
| EVID-S3PLL-ESP32SDR | https://github.com/lozaning/ESP32SDR @ `dbff7bb8ca8470e92e18de9cfd3f81aabe55f6f1` | Pre-5/6 `set_chanfreq` receiver. No SDM writer found. |
| EVID-S3PLL-MEAS | A-2026-134 Phase 2j / 2F reports in ESP32.esp-iq `docs/evidence/phase18-a134-slzb-iq/` | 2437 and 2462 anchors. Not re-measured here. |
| EVID-S3PLL-PLANNER | [PLL-VCO.md](PLL-VCO.md) | Integer evaluation of `esp32s3_plan_lo` for the anchor MHz values. |
