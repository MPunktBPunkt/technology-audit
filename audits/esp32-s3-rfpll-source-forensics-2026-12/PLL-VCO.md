# PLL, sigma-delta, 5/6, VCO

## Which formula is implemented where

The expressions

```
normal LO = 960 MHz + 30 MHz × W / 65536
5/6 LO    = 800 MHz + 25 MHz × W / 65536
```

are **not** assumed from a README. They are the integer planner in eSpDR `esp32s3/src/lo_plan.h` @ `f279bf8`, and the unit test `tests/lo_plan_test.c` checks the float form against that integer.

Exact code:

```
scaled = (hz * 65536 + step/2) / step          /* round-to-nearest, half up */
W      = scaled - 32 * 65536
pll_hz = (30000000 * scaled + 32768) / 65536
lo_hz  = (step * scaled + 32768) / 65536
```

| Item | Value in this function | Status |
|------|------------------------|--------|
| `W` | 24-bit difference `scaled - 32*65536`, written as three bytes | FACT of eSpDR |
| Word width of the fraction | 16 bits (`/ 65536`) | FACT |
| Rounding | one integer round, half away from zero via `+ step/2` before division | FACT |
| `step` normal | 30_000_000 Hz | FACT |
| `step` 5/6 | 25_000_000 Hz | FACT |
| Reference | comment: nominal 40 MHz crystal. Identity checked by the test: `hz * 4 * 65536 / (3 * 40_000_000)` equals the normal `scaled`. Because `(3/4)*40 MHz = 30 MHz` and `32*30 MHz = 960 MHz`. | FACT of the planner's algebra. Not a measurement of the board crystal. |
| Divider change | not inside the arithmetic. 5/6 is a later CKGEN bit. The 25 MHz step **is** `30 MHz * 5/6`. | FACT |
| Output | integer Hz, residual at most half a step | FACT (`lo_plan_test.c` bound `step/131072`) |

One step is `30000000/65536` = **457.763671875 Hz** normal, and `25000000/65536` = **381.4697265625 Hz** in 5/6.

esp-sdr and esp-iq do **not** contain this function. Their S3 frequency word is inside ROM `set_chanfreq` / `set_rf_freq_offset`. Those functions are `extern` with no body in the pinned trees. Status of "the ROM uses this `W`": **UNKNOWN**.

## Planner output if eSpDR were the writer

Computed from the integer function above. This is **not** a prediction of the product ROM.

| Requested | Mode | `W` | `W` hex | `pll_hz` | `lo_hz` | `lo − requested` |
|-----------|------|-----|---------|----------|---------|------------------|
| 2405 MHz | normal | 3156651 | `0x302aab` | 2405000153 | 2405000153 | +153 Hz |
| 2412 MHz | normal | 3171942 | `0x306666` | 2411999817 | 2411999817 | −183 Hz |
| 2437 MHz | normal | 3226556 | `0x313bbc` | 2437000122 | 2437000122 | +122 Hz |
| 2462 MHz | normal | 3281169 | `0x321111` | 2461999969 | 2461999969 | −31 Hz |
| 2484 MHz | normal | 3329229 | `0x32cccd` | 2484000092 | 2484000092 | +92 Hz |
| 2000 MHz | 5/6 | 3145728 | `0x300000` | 2400000000 | 2000000000 | 0 |
| 2210 MHz | normal | 2730667 | `0x29aaab` | 2210000153 | 2210000153 | +153 Hz |

The 2000 MHz row is the unit-test vector (`sdm_word == 0x300000`).

## 5/6 mode

| Question | eSpDR `f279bf8` | esp-sdr S3 `3ab3b65` | esp-iq |
|----------|-----------------|----------------------|--------|
| When | AUTO: `hz < 2_210_000_000` | `mhz >= 1842 && mhz < 2210` | never |
| What is programmed into the PLL | a normal-mode coordinate whose 5/6 is the request | `mhz * 1200` kHz, split into MHz + kHz, via `set_rf_freq_offset` | — |
| Register | `0x65` host 1, reg 0, bit 4 (`0x10`) | same bit, host 1, reg 0, mask `0x10` | not written |
| When the bit flips | after `configure_receiver`, then 3 ms | after RX PBUS setup, then 3 ms | — |
| Calibration mode | bit forced clear for the whole of `tune_pll` | `rx_lo_select(false)` before `set_chanfreq` | — |
| At 2405 / 2437 / 2462 | normal | normal | untouched, so whatever the PHY left |
| Hysteresis | none in the planner (threshold is a single compare) | none | — |
| Per-mode capacitor table | no; scan always runs in normal conversion | no S3 scan | no |

Why the mode exists, as source rather than as a story: below 2210 MHz the planner refuses normal mode (`ESP32S3_PLL_MIN_HZ`). The 5/6 path keeps the PLL coordinate inside 2210..2790 MHz while the receive LO is `5/6` of that coordinate. esp-sdr's comment says 1842..2209 "maps into the conservative 2210..2651 MHz PLL envelope". `1842*1.2 = 2210.4`, `2209*1.2 = 2650.8`. That envelope is the authors' software window, not a lock measurement in the current file.

A deleted comment in commit `9cfc5e0fbf` had said: measured S3 PLL lock 2196–2806 MHz on a VSG60 sweep dated 2026-10-01. That sentence is **not** in the tree at `3ab3b65`. It is an upstream note, not a result of this audit. eSpDR's compiled limits are 2210–2790 MHz, which are not the same numbers. Do not merge them into one lock range.

At 2.4 GHz the 5/6 bit is off in both open policies. It does not explain the A-134 passband.

## VCO capacitor calibration

| | eSpDR `tune_pll` | esp-sdr S2 `s2_pll_calibrate` | esp-sdr S3 |
|--|------------------|-------------------------------|------------|
| Runs on 2405? | yes, every retune | only if that S2 file is built | **no function** |
| Manual-cap bit | `0x62:11[6]` set | `0x62:11` bit 6 (`0x40`) set, and `0x62:0` bit 7 set | — |
| Code width | 9 bit, 0..511 | 9 bit, 0..511 | — |
| Low 8 bits | `0x62:1` | `0x62:1` | — |
| Ninth bit | `0x62:2[4]` via `(cap>>8)<<4` | `0x62:2[4]` via `(cap>>4)&0x10` | — |
| Dwell | 20 µs | 20 µs | — |
| Lock test | `(0x62:12 >> 2) & 3 == 0` | `(0x62:12 & 0x0c) == 0` (same two bits) | not read |
| Choice | longest consecutive run, midpoint `start + (len-1)/2` | same midpoint rule | — |
| Fail | restore saved `0x62:1/2/11`, return false | restore `0x62:1/2/0/11`, return false | ROM return is `void` |
| Persist | held until next `tune_pll` | held until next search | UNKNOWN (inside ROM) |
| Temperature | not in the source | not in the source | UNKNOWN |

C61/S31 `rx_pll_cal.h` is a different layout (`0x62:2[6]`, binary search, and it returns immediately when `mhz >= 2400`). It is compiled only for those two targets (`#error` otherwise). It is not an S3 fact.

Answer: on the **product**, the open source does not show a capacitor search after the frequency call. On **eSpDR**, the frequency word is written and a real 512-code scan follows. On **esp-sdr S3**, any scan would have to be inside the ROM, which this audit did not disassemble.

## PLL lock and a successful API

eSpDR `tune_pll` returns false if `0x62:7[1]` never sets in 100×20 µs, or if no capacitor code shows the window. `reconfigure` then returns `ESP_RADIO_PLL_FAILED` and does not continue into a successful status. A failed poll returns **before** restoring the previous SDM bytes. The scan-fail path does restore the capacitor registers.

esp-sdr S3: both ROM calls return `void`. `FREQ` replies `OK` after `prepare_rx`. Nothing reads `0x62:12`. S2's calibrate result is explicitly discarded: `(void)s2_pll_calibrate()`.

esp-iq: `prepare_rx` returns true after the ROM calls. Capture failure is a dump timeout or a leftover marker, not a PLL bit.

So a successful `CAP16` does **not** prove the RF LO landed on the requested MHz. That matters for the LO scans: an `OK` plus a dump is evidence the dump engine ran, not evidence the PLL window was in range.

## Frequency-model table

| Mode | Request range in that source | Divider | Formula in **open** source | VCO range in open source | Calibration in open source | Status for the **product** |
|------|------------------------------|---------|----------------------------|--------------------------|----------------------------|----------------------------|
| normal, eSpDR | 2210–2790 MHz | CKGEN bit 0 | `30 MHz × (32 + W/65536)` | not a Hz number; 512 codes | scan + `0x62:7[1]` | not the product writer |
| 5/6, eSpDR | 1841.666667–2325 MHz, AUTO only below 2210 | CKGEN bit 1 | `25 MHz × (32 + W/65536)` | same scan, while bit is 0 | same scan | not the product |
| esp-sdr S3 grid | 2412+5k, and 2484, and only if `FOFS==0` | bit left 0 at 2.4 GHz | none; `set_chanfreq(mhz, 0)` | none visible | ROM | this **is** the product for 2437 and 2462 |
| esp-sdr S3 off-grid | anything else in 100–6000, including 2405 | 5/6 only inside 1842–2209 | none; `set_rf_freq_offset` | none visible | ROM | **not** what esp-iq does at 2405 |
| esp-iq | 2400–2484, else forced 2412 | not written | none | none visible | ROM `set_chanfreq` | the A-134 path |
