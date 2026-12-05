# Evidence

| ID | Record | Status |
|----|--------|--------|
| EVID-153-LIBPHY | Arduino-ESP32 3.3.11 `esp32s3-libs` `ld/libphy.a`, IDF v5.5.5. Objects `phy_rfpll.o`, `phy_api.o`, `phy_reg.o`. Disassembly and relocations of `write_rfpll_sdm`, `set_rfpll_freq`, `set_rf_freq_offset`, `set_channel_rfpll_freq`, `set_chanfreq`, `chip_v7_set_chan`, `ram_write_pll_cap`, `read_pll_cap`, `wait_rfpll_cal_end`, `rfpll_cap_init_cal`, `ram_enable_wifi_agc`, `ram_disable_wifi_agc`, `phy_force_rx_gain`, `phy_get_rx_gain`, `phy_rx_band_set` | FACT of those instructions |
| EVID-153-ADCTRIG | IDF v5.3.2 `components/esp_phy/lib/esp32s3/librftest.a`, object `mac_common.o` function `adctrig`, and `phy_test.o` function `force_rx_gain`. The v5.5.5 package has no `adctrig` symbol | FACT of that archive |
| EVID-153-REPORT | `docs/evidence/2026-12-05-gate14-rf-forensics-88/REPORT.md` in ESP32.esp-capability | the desk note |

No board was opened. `.88` remained esp-iq `0.3.4`. `.89` remained esp-iq `0.3.8`.
