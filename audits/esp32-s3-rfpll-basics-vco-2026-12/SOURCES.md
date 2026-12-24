# Sources

Versions are the documents and trees this audit cited. Nothing here was retuned on hardware.

| ID | Document or tree | Version | Status of what it can support |
|----|------------------|---------|--------------------------------|
| EVID-RFPLL-TRM | ESP32-S3 Technical Reference Manual, https://documentation.espressif.com/esp32-s3_technical_reference_manual_en.pdf | v1.8, chapter 7 (Reset and Clock), especially 7.2.4.1 and 7.2.4.3; `RTC_CNTL_BBPLL_*` | OFFICIAL digital clock tree. No RFPLL map. |
| EVID-RFPLL-DS | ESP32-S3 Series Datasheet, https://documentation.espressif.com/esp32-s3_datasheet_en.pdf | v2.2, sections 4.3.1.1–4.3.1.3 and Table 6-1 | OFFICIAL 2.4 GHz receiver, transmitter, and clock generator; Wi-Fi channel centers 2412–2484 MHz. |
| EVID-RFPLL-HDG | ESP32-S3 Hardware Design Guidelines, schematic checklist, clock source | page fetched 2026-12-03 from `documentation.espressif.com` … `/esp32s3/schematic-checklist.html` | OFFICIAL: firmware supports a 40 MHz crystal; load-cap trim is judged on a 2.4 GHz TX tone, target within ±10 ppm. |
| EVID-RFPLL-IDF | espressif/esp-idf `components/soc/esp32s3/include/soc/regi2c_bbpll.h` and `components/hal/esp32s3/include/hal/clk_tree_ll.h` | tag v5.4.2 | OFFICIAL source for the digital BBPLL on regi2c `0x66`. |
| EVID-RFPLL-A135 | `audits/esp32-s3-rfpll-source-forensics-2026-12/` | A-2026-135, started 2026-12-03 | Prior FACT / REJECTED / UNKNOWN. Not re-derived. |
| EVID-RFPLL-ESPDR | h0m3us3r/eSpDR | `f279bf823eee41796dfd1ac21f13e1ed9b418c82` | REVERSE ENGINEERED planner, SDM writes, VCO scan, CKGEN bit. Same pin as A-2026-135. |
| EVID-RFPLL-ESPSDR | ESPARGOS/esp-sdr | `3ab3b65bb62f2d9427ee33c2c3b627427e729294` | REVERSE ENGINEERED 5/6 policy and filter menu. Same pin as A-2026-135. |
| EVID-RFPLL-BASE | ESP32.esp-iq `docs/evidence/phase18-a134-slzb-iq/freq-baseline/REPORT.md` | FW 0.3.3, board MAC `68:b6:b3:29:33:9c` | OBSERVED register rows. |
| EVID-RFPLL-PROBE | ESP32.esp-iq `docs/evidence/phase18-a134-slzb-iq/pll-probe/REPORT.md` | FW 0.3.2, same MAC; disassembly of core 3.3.11 `libphy.a` and `esp32s3_rev0_rom.elf` `rom_chan_to_freq` @ `0x40035e3c` | OBSERVED CW and register image; REVERSE ENGINEERED channel map and truncating formula. Not repeated here. |

Local ROM ELF used by the earlier disassembly, not re-opened in this audit: `/home/martin/.espressif/tools/esp-rom-elfs/20240305/esp32s3_rev0_rom.elf`.

Arduino-ESP32 3.3.11 is the core named in the pll-probe report. This audit did not link a new ELF.

Blogs and forum posts were not used.
