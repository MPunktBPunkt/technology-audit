# BANDWIDTH / BBTOP

## What the product does

`EspSdrCaptureAdapter.cpp` has no `BANDWIDTH`, no `LPF`, and no write to `0x67`. After `set_chanfreq` it enables RX and calls `rom_rx_gain_force(0, 0)`.

The analog filter left by Wi-Fi init plus `set_chanfreq` is therefore the live setting. Its numeric code is **UNKNOWN** until something reads `0x67:4` and `0x67:5`. esp-sdr's `LPF?` command does that read. The product does not send it.

A later `FREQ` calls `set_chanfreq` again and still does not write BBTOP. Whether the ROM call itself rewrites `0x67` is UNKNOWN.

## What esp-sdr does when asked

Default `rx_filter = -1` ("restores the PHY-calibrated automatic mode"). `BANDWIDTH <mhz>` sets `rx_filter = rx_bandwidth_dcap(mhz)`. `LPF AUTO` sets −1. `LPF <0..63>` stores the raw code. The code is applied only around a capture, to **both** `0x67:0:4` and `0x67:0:5`, low 6 bits, and restored afterwards.

`rx_filter_apply` is not called from `s3_tune`. A `FREQ` change does not by itself re-apply the filter. The next capture does, if a code was stored.

## The S3 curve is not the live setting

`rx_bandwidth.h` for S3, comment in the file: measured noise spectrum at 2300 MHz, gain 75, 80 MS/s, 12 snapshots per code, median windowed FFTs, approximate −3 dB **full width**.

| Code (`dcap`) | Nominal full width in that table (MHz) | Register | Status |
|---------------|------------------------------------------|----------|--------|
| 0 | 69 | `0x67:4` and `:5` bits 5:0, only if a command stored this code | FACT of the table |
| 4 | 51 | same | FACT of the table |
| 8 | 45 | same | FACT of the table |
| 16 | 33 | same | FACT of the table |
| 24 | 25 | same | FACT of the table |
| 32 | 21 | same | FACT of the table |
| 48 | 16 | same | FACT of the table |
| 60 | 13 | same | FACT of the table |

`RX_BANDWIDTH_MIN` for S3 is 13 and `RX_BANDWIDTH_MAX` is 69. Those macros are the ends of this table. They are **not** "the S3 is currently 13–69 MHz wide".

The comment says approximate −3 dB full width. It does not say −6 dB. The A-134 −6 dB edges near −12 and +10 MHz are a different metric. A two-sided width of about 22 MHz sits next to table codes 32 (21) and 24 (25). That is a numerical resemblance, not an identification of the live code.

## eSpDR's other filter

eSpDR `set_width` writes `FE_WIDTH_REG` and then `I2C_BB_FILTER` (`0x67`) registers 4/5 for width 20, or 6/7 for width 40. The product does not call `set_width`. Do not read the eSpDR 20-vs-40 choice as the product's current code.

## Why the observed RX width can be ~±10–12 MHz

| Candidate | Source status |
|-----------|----------------|
| Digital Nyquist of rate 0/1/6 (±40 / ±20 / ±8 MHz) | REJECTED as the limit. The same occupied width showed up across rates in A-134, and the rate bits only change `DUMP_CTRL` 15/16. |
| CAP16 taking 8 of 10 bits | REJECTED as a bandwidth limit. It drops LSBs. It does not set the analog cutoff. |
| The 13–69 table as "the" bandwidth | REJECTED. It is a menu of codes. |
| esp-iq wrote a narrow BBTOP | REJECTED. It writes none. |
| PHY-auto left a mid-table code (~20 MHz class) | HYPOTHESIS. Compatible with the table and with the measured edges. Not read back. |
| `set_chanfreq` installs a Wi-Fi 20 MHz analog path | HYPOTHESIS. The TX tree calls `esp_phy_cbw40m_en(false)` on its own init. The RX product does not. No S3 source here shows `set_chanfreq` writing `0x67`. |

## Current setting

| Item | Value | Status |
|------|-------|--------|
| `ACTUAL_CURRENT_SETTING` of `0x67:4/5` on the A-134 firmware | not in the source and not read at runtime in this audit | UNKNOWN |
| Who would set it | PHY init and possibly the ROM channel call | UNKNOWN which one last wrote it |
| Can esp-iq change it today | not by a command | FACT |
| Re-applied on every `FREQ` | the product never applies it; esp-sdr applies a stored code at the next capture only | FACT |
