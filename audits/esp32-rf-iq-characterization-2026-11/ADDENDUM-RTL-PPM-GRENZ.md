# A-2026-133 Addendum — RTL PPM + TX Grenzfrequenzen

Date: 2026-11-30  
Parent: A-2026-133  
Product SoT: `ESP32.esp-iq` → `docs/evidence/phase17b/rtl/EVAL-PPM-GRENZ.md`

## Findings (FACT / scoped)

1. **LXC USB passthrough** repaired; `rtl_test` / `rtl_sdr` open OK on CT100.
2. **PPM** via `rtl_test -p`: cumulative **27** (9 samples).
3. This stick’s R820T **PLL fails below ~2418 MHz** (with −p 27 / offset tune).
4. Qualitative ESP↔RTL CW compare **PASS** using TX BB **+12 MHz**, RTL center **2424 MHz**, ppm 27. Antenna **LIMITED**; not a calibration reference; absolute RF/dBm **not claimed**.
5. TX Grenzfrequenzen @ ESP rate0: relative BB **detectable ≈ ±15 MHz**; collapse at **±20 MHz** (TX DAC Nyquist @ 40 MS/s). A-127 trust span **unchanged (±5 MHz)**.

## Non-claims

No absolute RF Hz, no dBm, no trust-span expansion, no WLAN decode from RTL.
