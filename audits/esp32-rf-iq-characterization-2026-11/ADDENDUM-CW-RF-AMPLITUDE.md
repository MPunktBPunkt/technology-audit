# A-2026-133 Addendum — CW RF amplitude vs carrier

Date: 2026-11-30  
Parent: A-2026-133  
Product SoT: `docs/PHASE17B-CW-RF-AMPLITUDE-RESPONSE.md`

## Claims (scoped)

| ID | Claim | Class |
|----|-------|-------|
| C-RFCHAR-AMP-001 | Relative CW amplitude `20·log10(rms)` vs Wi-Fi TX carrier labels 2412–2472 MHz (BB=+2 MHz fixed, f_ref=2412) was measured | FACT |
| C-RFCHAR-AMP-002 | Mean acquisition ≈12 s/point; full grid+coarse ≈218 s | FACT |
| C-RFCHAR-AMP-003 | TX `FREQ`/`CH` now retunes `set_chanfreq` on next HOLD | FACT (firmware) |
| C-RFCHAR-AMP-004 | 1800/2050/2300/2500 experimental `FREQ` does **not** establish absolute RF coverage | FACT / REJECTED-as-abs-proof |
| C-RFCHAR-AMP-005 | ±15 MHz BB edge is not the absolute RF carrier limit | FACT (prior) / REJECTED confusion |
| C-RFCHAR-AMP-006 | Absolute dBm / calibrated RF frequency response | UNKNOWN (not claimed) |

## Separation

- **TX RF frequency coverage (programmable):** Wi-Fi grid 2412–2472 (CH 1–13) — measured amplitude curve.  
- **TX RF absolute Hz outside grid:** UNKNOWN.  
- **RX observation:** Wi-Fi LO grid only.  
- **Relative amplitude response:** YES (in-band).  
- **Frequency linearity / BB edges:** separate prior work.  
- **Measurement trust:** A-127 ±5 MHz unchanged.  
- **Absolute RF calibration:** none.
