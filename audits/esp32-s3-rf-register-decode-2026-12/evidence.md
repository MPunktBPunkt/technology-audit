# Evidence — A-2026-148

| ID | What | Status | Where |
|----|------|--------|-------|
| `EVID-148-147` | The eleven-channel associated series this decode uses | FACT / LAB | ESP32.esp-capability `docs/evidence/2026-12-04-gate-rf-channel-sweep-88/softap/`, audit A-2026-147 |
| `EVID-148-TABLE` | Channel, nominal MHz, five bytes, truncating word, ceiling form | FACT / DESK | `docs/evidence/2026-12-04-gate-rf-register-decode-88/channel-register-table.csv` and `analysis.md` |
| `EVID-148-HEADERS` | IDF 5.5.5 regi2c headers have no block 0x62 or 0x63. PHY and Wi-Fi archives export the channel and RF-PLL symbol names listed there | FACT / DESK | `source-correlation.md`, `register-map.json` |

No new capture. `.88` stayed on esp-iq `0.3.4` and `.89` stayed on esp-iq `0.3.8`. `rom_chip_i2c_writeReg`, `set_chanfreq`, and `write_rfpll_sdm` were not called.
