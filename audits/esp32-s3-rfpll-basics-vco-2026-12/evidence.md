# A-2026-136 Evidence

Desk classification, 2026-12-03. No new capture.

| ID | Pointer | Notes |
|----|---------|-------|
| EVID-RFPLL-TRM | ESP32-S3 TRM v1.8 chapter 7, https://documentation.espressif.com/esp32-s3_technical_reference_manual_en.pdf | `PLL_CLK` 320/480 MHz, `XTAL_CLK` 40 MHz, Wi-Fi requires CPU on `PLL_CLK`, `BB_PLL` power bits. |
| EVID-RFPLL-DS | ESP32-S3 Datasheet v2.2, https://documentation.espressif.com/esp32-s3_datasheet_en.pdf | Sections 4.3.1.1–4.3.1.3, Table 6-1. |
| EVID-RFPLL-HDG | ESP32-S3 Hardware Design Guidelines, crystal section | 40 MHz only; TX-tone trim ±10 ppm. |
| EVID-RFPLL-IDF | esp-idf v5.4.2 `regi2c_bbpll.h`, `clk_tree_ll.h` | Digital BBPLL block `0x66`. |
| EVID-RFPLL-A135 | `audits/esp32-s3-rfpll-source-forensics-2026-12/` | Prior claims `C-S3PLL-003`, `C-S3PLL-007`, `C-S3PLL-008`, `C-S3PLL-010`, `C-S3PLL-014`, `C-S3PLL-015`. |
| EVID-RFPLL-ESPDR | https://github.com/h0m3us3r/eSpDR @ `f279bf823eee41796dfd1ac21f13e1ed9b418c82` | `lo_plan.h`, `radio.c`, `board.h`. |
| EVID-RFPLL-ESPSDR | https://github.com/ESPARGOS/esp-sdr @ `3ab3b65bb62f2d9427ee33c2c3b627427e729294` | `rx_lo.h`, `rx_bandwidth.h`. |
| EVID-RFPLL-BASE | ESP32.esp-iq `docs/evidence/phase18-a134-slzb-iq/freq-baseline/REPORT.md` | Four product `W` rows, FW 0.3.3. |
| EVID-RFPLL-PROBE | ESP32.esp-iq `docs/evidence/phase18-a134-slzb-iq/pll-probe/REPORT.md` | Offset-path CW, channel map, truncating formula, FW 0.3.2. |
