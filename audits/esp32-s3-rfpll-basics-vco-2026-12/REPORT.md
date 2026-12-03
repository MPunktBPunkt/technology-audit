# ESP32-S3 RFPLL basics, fractional-N, and VCO

Desk classification, 2026-12-03. No new capture. No firmware change.

This audit does not repeat the source matrix or the silicon table of [A-2026-135](../esp32-s3-rfpll-source-forensics-2026-12/REPORT.md). Those facts are cited. What is new is the split between a textbook PLL block, the official digital PLL, and the 2.4 GHz clock generator, and the status of each block on the product RX path.

Pins: [SOURCES.md](SOURCES.md).

## 1. Executive Summary

The ESP32-S3 has a documented digital PLL and a documented 2.4 GHz radio clock generator. They are not the same circuit.

The digital PLL is `PLL_CLK`, 320 MHz or 480 MHz, from the 40 MHz crystal. ESP-IDF programs it on regi2c block `0x66` and calls that block BBPLL. It has its own reference-divider field, charge-pump field, calibration bits, and a lock bit. Wi-Fi and Bluetooth LE are allowed to run only while the CPU clock is taken from this PLL. That is a digital-domain dependency. It is not the 2.4 GHz LO equation.

The radio clock generator, in the datasheet, produces quadrature 2.4 GHz clocks. Inductors, varactors, filters, regulators, dividers, and on-chip calibration are inside the chip. The datasheet does not give a PFD frequency, a feedback modulus, a VCO hertz value, a capacitor-code width, or a lock-bit address. Official text therefore stops at "there is a calibrated 2.4 GHz quadrature synthesizer."

On the product, `set_chanfreq(mhz, 0)` is a channel API. The measured word `W` for 2405 MHz is the 2412 MHz word. Grid labels 2412, 2437, and 2462 match the truncating 30 MHz formula recovered from `libphy.a`, not the eSpDR round. That formula is reverse-engineered from the PHY blob. It is not an Espressif specification. The eSpDR normal and 5/6 formulas are the eSpDR planner only.

`0x65:0` bit 4 was clear at every 2.4 GHz product read, so the 5/6 selector those projects use was off. `0x67:4` and `0x67:5` read `0x20`. That is a raw byte. It is not a bandwidth in hertz. `0x62:7` bit 1 was set and `0x62:12` was `0`. Those are the bits eSpDR polls. They are not established as a PLL-lock flag.

What is still missing for the next RFPLL investigation: the reference divider into the radio PLL, the PFD frequency, the feedback divider, the VCO frequency, the output-divider ratio, the capacitor code that was kept, a proven lock bit, and an absolute hertz reference.

## 2. PLL Basics

A charge-pump PLL used as an RF local oscillator has this shape:

```
reference
  → reference divider
  → phase-frequency detector
  → charge pump and loop filter
  → VCO
  → output divider
  → RF LO
feedback divider (integer, or fractional via a modulator)
  back to the phase detector
```

The locked relation is `f_out = f_ref / R * N`, or `f_out = f_ref / R * (N + f)` when the feedback divider is fractional. `R` is the reference divider. `N + f` is the feedback divider. The phase detector runs at `f_ref / R`.

Which of these the S3 RX path forces us to keep:

| Block | Keep it in the S3 RX account? | Why |
|-------|-------------------------------|-----|
| Reference | Yes, as a question | The crystal moves the 2.4 GHz carrier (official hardware guideline). The divider into the radio PLL is not published. |
| Reference divider and PFD frequency | Yes, as UNKNOWN | No public number. The digital PLL's `div_ref` is a different block. |
| Phase detector, charge pump, loop filter | Only as the reason a lock takes time | Datasheet says the generator is integrated and calibrated. No radio charge-pump register is named. |
| VCO and its tuning voltage | Yes, as a question | Datasheet names varactors. No tuning-voltage read exists on the product path. |
| VCO capacitor bank | Yes, as REVERSE ENGINEERED, not as an official width | eSpDR scans 512 codes. The PHY blob has a capacitor-calibration call. The code kept on our chip was not read. |
| Output divider, including 5/6 | Yes, but it was off at 2.4 GHz | Observed CKGEN bit 4 clear. The ratio itself is from eSpDR and esp-sdr, not from a new measurement. |
| Feedback divider and fractional word | Yes | The three `0x63` bytes are the observed `W`. The modulus 65536 is from the reverse-engineered formula, not from a TRM. |
| Lock detector | Yes, as UNKNOWN | A successful `CAP16` does not read one. See A-2026-135 `C-S3PLL-008`. |

A sentence of the form "a fractional-N PLL usually has a sigma-delta modulator" is a textbook statement. It does not name an ESP32-S3 bit.

## 3. Fractional-N / Sigma-Delta

Integer-N uses a whole feedback divider. The LO step is then the PFD frequency, or that frequency after a fixed output divider. Fractional-N keeps the same PFD rate and dithers the instantaneous divider so the average is `N + f`. A sigma-delta modulator is the usual dither. Its average equals the fraction. Its pattern produces fractional spurs. That is the textbook role.

```
fractional command
  → sigma-delta
  → instantaneous feedback divider
  → PLL feedback
```

What we may say about the S3:

| Item | Status | Source |
|------|--------|--------|
| Word width seen in eSpDR | 24-bit `W`, fraction modulo 65536 | REVERSE ENGINEERED. eSpDR `lo_plan.h` @ `f279bf8`. Already `C-S3PLL-003`. |
| eSpDR normal: `f_LO = 960 MHz + 30 MHz * W / 65536` | REVERSE ENGINEERED, that planner only | Same file. Algebra: `30 MHz = 40 MHz * 3/4`, `960 MHz = 32 * 30 MHz`. Not a board measurement. |
| eSpDR 5/6: `f_LO = 800 MHz + 25 MHz * W / 65536` | REVERSE ENGINEERED, that planner only | `25 MHz = 30 MHz * 5/6`. The 5/6 change is a later CKGEN bit, not a second formula inside the arithmetic. |
| PHY blob, crystal selector 0: `W = trunc(f_Hz * 65536 / 30000000) - 32*65536` | REVERSE ENGINEERED | `libphy.a` `phy_rfpll.o`, core 3.3.11, as written in the product pll-probe report. Not re-disassembled here. |
| Those formulas are the ESP32-S3 specification | REJECTED | No TRM or datasheet states them. |
| `0x63:3/4/5` hold that `W` on a Wi-Fi-grid `set_chanfreq` | INFERENCE | Observed bytes match the truncating formula at 2412, 2437, and 2462. The block name "sigma-delta" is eSpDR's, not Espressif's. |
| `0x63:0 = 0x17` after the product call | OBSERVED byte | eSpDR writes `0x07` then `0x17` around the three bytes. The bit names inside `0x17` are UNKNOWN. |
| Fractional spurs on this board | UNKNOWN | Not measured here. |

One normal count of the eSpDR fraction is `30000000/65536` = 457.763671875 Hz. The one-count gap between trunc and round at 2437 MHz (`0x313bbb` versus `0x313bbc`) is that step. It is not a measured RF error.

## 4. VCO Basics

A VCO converts a tuning voltage into a frequency. The voltage range is finite, so one continuous band does not cover every channel. A capacitor bank switches the tank until the wanted frequency sits inside the voltage window the loop can hold. Calibration is that search, plus any amplitude or quadrature trim. The datasheet says the 2.4 GHz generator includes varactors and built-in calibration. It does not say how many capacitors, what the tuning voltage is, or what frequency the tank runs at before an output divider.

Why a capacitor bank exists at all: without it the varactor would have to span the whole LO range at a legal control voltage, which costs phase noise and often does not lock at the edges. The bank picks a coarse band. The loop then does the fine tune. That paragraph is textbook. The S3 evidence is narrower:

| Question | Status |
|----------|--------|
| VCO frequency range in hertz | UNKNOWN. eSpDR's `pll_hz` is the PLL coordinate, not a measured tank frequency. A-2026-135 Q6. |
| Tuning voltage | UNKNOWN. No product read. |
| Official existence of varactors and calibration | OFFICIAL. Datasheet 4.3.1.3. |
| 9-bit code, 0..511, longest run, midpoint | REVERSE ENGINEERED of eSpDR `tune_pll` and of esp-sdr's S2 scanner. Not present in open S3 product code. A-2026-135 `C-S3PLL-007`. |
| Output divider versus the VCO | UNKNOWN as a hertz ratio. The 5/6 CKGEN bit is a separate, observed switch and was off at 2.4 GHz. |

## 5. VCO Calibration

eSpDR `tune_pll` @ `f279bf8` is the only open S3 scan this line of audits has read. It sets manual-cap `0x62:11[6]`, walks 512 codes in `0x62:1` and `0x62:2[4]`, waits 20 µs, accepts `(0x62:12 >> 2) & 3 == 0`, and keeps the midpoint of the longest run. It polls `0x62:7[1]` for up to 100×20 µs and treats that bit as cal-done for that function. esp-sdr's own note says those window bits are not reported as lock, because some chips still received outside the window. S2 and C61 scanners are different code and are not an S3 fact.

The product pll-probe report says `set_rfpll_freq` calls `rfpll_cap_init_cal`, a walk of block `0x62`, inside the PHY blob. The application does not scan. The code that walk kept was not read back.

| Field | What was seen | Status |
|-------|---------------|--------|
| `0x62:1` low 8 cap bits | Written by eSpDR. Not read on the product rows. | REVERSE ENGINEERED write. Product value UNKNOWN. |
| `0x62:2[4]` ninth cap bit | eSpDR write. Not read on the product. | REVERSE ENGINEERED. Product value UNKNOWN. |
| `0x62:0` bits 6 and 5 | eSpDR toggles them around cal restart. Not in the product read set. | REVERSE ENGINEERED. Product value UNKNOWN. |
| `0x62:11[6]` | eSpDR manual-cap bit. Not in the product read set. | REVERSE ENGINEERED. Product value UNKNOWN. |
| `0x62:7` | Product read `0x03`, so bit 1 was set, after `set_chanfreq` of 2412, 2437, 2462, and 2405. | OBSERVED value. eSpDR uses bit 1 as cal-done. Not a proven lock flag. |
| `0x62:12` | Product read `0x00`, so bits 3:2 were 0. | OBSERVED value. eSpDR treats that compare as "inside window". Not a proven lock flag. |
| `0x62:7` or `0x62:12` is the PLL-lock bit | — | REJECTED as a claim. The reads are real. The name "lock" is not. |

The digital BBPLL has its own calibration-done and lock bits on block `0x66` register 8 (`I2C_BBPLL_OR_CAL_END`, `I2C_BBPLL_OR_LOCK`). Those bits belong to the 320/480 MHz PLL. They were not read here, and they are not `0x62`.

## 6. ESP32-S3 RFPLL Architecture

### Digital / system PLL — OFFICIAL

TRM v1.8 chapter 7:

- `XTAL_CLK` is the external crystal clock, stated as 40 MHz.
- `PLL_CLK` is an internal PLL clock, 320 MHz or 480 MHz, selected by `SYSTEM_PLL_FREQ_SEL`.
- With `PLL_CLK` at 480 MHz, `SYSTEM_CPUPERIOD_SEL` divides it by 6, 3, or 2 to 80, 160, or 240 MHz.
- Wi-Fi and Bluetooth LE run only when `CPU_CLK` uses `PLL_CLK`. Stopping `PLL_CLK` requires Wi-Fi and Bluetooth LE to be in low-power mode first.
- The TRM names `RTC_CNTL_BBPLL_*` power bits for `BB_PLL`. It does not describe a 2.4 GHz fractional-N register map.

ESP-IDF v5.4.2, `regi2c_bbpll.h`: "Register definitions for digital PLL (BBPLL)", `I2C_BBPLL` = `0x66`, host 1. `clk_tree_ll.h` `clk_ll_bbpll_set_config`, for 40 MHz and 480 MHz, writes `div_ref = 0`, `div7_0 = 8`, `dchgp = 5`. The function does not state a closed-form `f_pfd`. Do not read `div_ref` as the radio reference divider.

Hardware design guidelines: the ESP32-S3 firmware supports a 40 MHz crystal. The guideline tells the designer to watch a 2.4 GHz TX tone and trim the crystal load until the offset is inside ±10 ppm. So the crystal is a reference for the radio carrier, not only for the CPU. The divider between that pin and the radio phase detector is not given. Status of "how the reference enters the RFPLL": the crystal is on the RF path (OFFICIAL, via the TX-offset procedure). The internal ratio is UNKNOWN.

Datasheet v2.2 table 6-1: Wi-Fi operating-channel center frequencies 2412–2484 MHz. That is the channel grid, not a statement that `set_chanfreq` accepts every integer in between.

### 2.4 GHz clock generator — OFFICIAL, then a wall

Datasheet 4.3.1.1–4.3.1.3:

- The receiver demodulates 2.4 GHz to quadrature baseband and digitizes it. RF filters, AGC, DC-offset cancellation, and baseband filters are on chip.
- The clock generator produces quadrature 2.4 GHz clocks for RX and TX. Inductors, varactors, filters, regulators, and dividers are integrated. Calibration and self-test are on chip. Quadrature and phase noise are trimmed on chip.

No register number appears in that section. ROM and the closed PHY library (`libphy.a` in Arduino core 3.3.11) are what actually program the radio. Public ESP-IDF programs the digital BBPLL. It does not publish `set_chanfreq`.

### What the RX path has to account for

1. The LO is the radio clock generator, not `PLL_CLK` and not block `0x66`.
2. `set_chanfreq` is a channel call. Off-grid megahertz is not passed into the fractional word. See section 8.
3. The fractional word, the 5/6 bit, the capacitor walk, and the filter bytes are whatever that call and the PHY blob leave behind. Open product code does not write them.
4. Absolute hertz is still unknown. A-2026-135 `C-S3PLL-014`.

## 7. Register Map

Only fields a cited source writes or a cited product log reads. Bit names that are not in that source are not invented. "Meaning" is the meaning in that source.

| Register | Function in the cited source | Bits | Status | Source |
|----------|------------------------------|------|--------|--------|
| regi2c `0x66` | Digital BBPLL, 320/480 MHz | `div_ref`, divider byte, charge pump, `OR_LOCK` bit 7 of reg 8, `OR_CAL_*` | OFFICIAL (ESP-IDF header) | `regi2c_bbpll.h`, `clk_tree_ll.h` @ v5.4.2 |
| `0x62` | eSpDR name RFPLL. Product reads of `:7` and `:12` only. | see section 5 | REVERSE ENGINEERED name. OBSERVED bytes `0x03` and `0x00` on the product grid reads. Other fields UNKNOWN on the product. | eSpDR `board.h`; freq-baseline REPORT |
| `0x63:3/4/5` | Three bytes of `W`, high byte in reg 3 | 7:0 each | OBSERVED on the product. The sigma-delta name is eSpDR's. | freq-baseline; eSpDR `tune_pll` |
| `0x63:0` | Byte around the word. eSpDR writes `0x07` then `0x17`. Product read `0x17` after `set_chanfreq`. | whole byte | OBSERVED value. Bit names UNKNOWN. | same |
| `0x65:0` bit 4 | 5/6 selector in eSpDR and esp-sdr. Mask `0x10`. Other bits preserved by those writers. | 4 | OBSERVED clear (`0x65:0 = 0x63`) on the product 2.4 GHz rows. Not "the current RF mode" as a general decoding of the whole byte. | freq-baseline; A-2026-135 Q5 |
| `0x65:0` bits other than 4 | present in the read `0x63` | 7:5, 3:0 | UNKNOWN | the read shows them; no source here names them |
| `0x67:4` and `0x67:5` | eSpDR name BB filter. Product label `BBTOP_67_PACK = (reg4 << 8) \| reg5`. | each byte read `0x20` | OBSERVED raw bytes. Not a hertz value. | freq-baseline; eSpDR `board.h` |

Host for the eSpDR and esp-sdr S3 radio writes is 1. The product read of `0x67` was taken on host 0 and host 1, and both returned `0x20`. Classic ESP32 uses a different host for the CKGEN block. Do not copy host 1 onto that chip.

## 8. set_chanfreq()

Architectural place, from the product pll-probe disassembly (core 3.3.11, ROM `rom_chan_to_freq` at `0x40035e3c`), classified here and not re-done:

`set_chanfreq(mhz, second)` does not pass `mhz` into the fractional formula. It reduces the argument to an 8-bit channel and calls `chip_v7_set_chan`. That calls `set_channel_rfpll_freq`, which turns the channel number into a megahertz value and then calls `set_rf_freq_offset`.

`rom_chan_to_freq`: channel 0 or greater than 14 returns 2412; channel 14 returns 2484; channel n in 1..13 returns `2412 + (n-1)*5`.

So the call is a channel API. The fractional word is computed one hop later, from the mapped megahertz. VCO calibration, if it runs, is inside `set_rfpll_freq` in the PHY blob, not in `EspSdrCaptureAdapter.cpp`. The second argument of `set_chanfreq` is still unnamed. A-2026-135 left it UNKNOWN. This audit does not name it.

Observed on FW 0.3.3, RX MAC `68:b6:b3:29:33:9c`, after `prepare_rx` and before `dump_once` (freq-baseline):

| Requested MHz | Argument of `set_chanfreq` | `W` from `0x63:3/4/5` |
|---------------|----------------------------|------------------------|
| 2412 | 2412 | `306666` |
| 2437 | 2437 | `313bbb` |
| 2462 | 2462 | `321111` |
| 2405 | 2405 | `306666` |

FACT: `set_chanfreq(2405, 0)` and `set_chanfreq(2412, 0)` left the same `W`. The internal cause is a separate statement: the channel map sends an illegal channel to 2412, and 2405 is not a channel 1..14. That cause is REVERSE ENGINEERED from the ROM function, and it agrees with the observed word. It is not an extra measurement.

`0x313bbb` at 2437 MHz equals the truncating PHY formula and is one count under eSpDR's round. `0x321111` at 2462 MHz matches both. The eSpDR table is still not what the product wrote at 2405. A-2026-135 `C-S3PLL-015` stays REJECTED.

## 9. set_rf_freq_offset()

Not implemented. Not called by CAP16.

The only product prototype is the local `extern` in `EspSdrCaptureAdapter.cpp`. `tune_rx` path 1 calls `set_chanfreq(2412, 0)` and then `set_rf_freq_offset(0, mhz, 0)`. That path is reached from `PLLPROBE` / `PLLCAP` only.

Signature in that file: `set_rf_freq_offset(unsigned crystal, unsigned mhz, int offsetKhz)`.

From the same pll-probe disassembly: the function calls `set_rfpll_freq` with the megahertz value. For crystal selector 0 the blob treats the crystal as 40 MHz and uses the truncating formula in section 3. Selector 1 is 26 and selector 2 is 32 in that blob. Selector 0 is the path the lab command uses.

What the call actually changed, on that one board, with the TX also on a `set_chanfreq` / NCO tone (pll-probe):

| RX path | Peak of a +500 kHz tone sent at TX `FREQ 2412` |
|---------|-------------------------------------------------|
| product `set_chanfreq(2405)` | +507812.5 Hz |
| `set_chanfreq(2412)` + `set_rf_freq_offset(0, 2405, 0)` | +7503906.25 Hz |

Difference about 6.996 MHz. The common two-bin offset cancels. This is a differential result. Absolute hertz stays unknown because the TX uses the same ROM class.

After the offset call, blocks `0x63`, `0x62`, and `0x65` read as 0, while `0x67` still read `0x20`. The pll-probe report says that zero image is not a PLL word of zero: `set_rf_freq_offset` returns from the capacitor search, and only the longer `set_chanfreq` path left `0x63:0 = 0x17` with the word readable.

So the API reaches the radio frequency function (REVERSE ENGINEERED) and it moved the baseband peak by about one Wi-Fi channel step (OBSERVED, differential). It is not "a direct write of `W` that is still visible when the call returns." That stronger reading is REJECTED by the zero image.

## 10. Current Product Evidence

All of it is prior evidence. This audit adds no row.

| Record | Where | What it already settled |
|--------|-------|-------------------------|
| Four-row `W` table | `docs/evidence/phase18-a134-slzb-iq/freq-baseline/REPORT.md`, FW 0.3.3 | 2412, 2437, 2462, 2405 words; `0x65:0 = 0x63`; `0x67:4/5 = 0x20` on both hosts; `0x62:7 = 0x03`; `0x62:12 = 0x00` |
| Two-path CW | `pll-probe/REPORT.md`, FW 0.3.2 | 2405 product path stays on the 2412 word; offset path moves the peak by about 7 MHz; register image after the offset call is not the word |
| Channel map and truncating formula | same pll-probe report | ROM and `libphy.a` classification used in sections 3, 8, and 9 |
| WLAN anchors near baseband 0 | A-2026-134 via A-2026-135 `C-S3PLL-014` | Channel-level agreement only. Not a hertz law. |
| Zigbee miss | A-2026-134 | Not reopened. A-2026-135 already refused to recast it as a bandwidth miss. |

`BBTOP_67_PACK` in the product log is `(reg4 << 8) | reg5`. For these rows that is `0x2020`. No source in this audit maps `0x2020` to a bandwidth in hertz. esp-sdr's noise table lists code 32, which is the low 6 bits of `0x20`, as an approximate full width. A-2026-135 `C-S3PLL-010` remains a HYPOTHESIS that the measured passband is that table entry. There is no function named PHY-AUTO on the product path. `prepare_rx` ends with the existing pbus sequence, a 3 ms wait, and `rom_rx_gain_force(0, 0)`.

## 11. Architecture Diagram

```
40 MHz crystal pin                          OFFICIAL that the radio carrier moves with it
    │                                       UNKNOWN how many times the RFPLL divides it
    ▼
Reference path into the radio PLL           UNKNOWN
    │
    ▼
PFD / reference divider of the RFPLL        UNKNOWN
    │                                       (digital BBPLL div_ref is block 0x66, not this)
    ▼
Fractional word W on 0x63:3/4/5             OBSERVED bytes
    │                                       INFERENCE that grid channels match the PHY trunc formula
    │                                       REVERSE ENGINEERED formula, not a TRM
    ▼
Radio clock generator / RFPLL               OFFICIAL that a 2.4 GHz quadrature generator exists
    │                                       REVERSE ENGINEERED that block 0x62 is its register block
    ▼
VCO                                         OFFICIAL varactors
    ├── tuning voltage                      UNKNOWN
    ├── capacitor bank                      REVERSE ENGINEERED scan inside the PHY blob
    │                                       UNKNOWN which code was kept
    └── calibration bits 0x62:7 and :12     OBSERVED bytes; not a proven lock flag
    │
    ▼
RF output divider / CKGEN 0x65:0[4]         OBSERVED clear at 2.4 GHz
    │                                       REVERSE ENGINEERED 5/6 meaning; silicon ratio not remeasured
    ▼
RX LO                                       UNKNOWN in absolute hertz
    │
    ▼
Mixer to quadrature baseband                OFFICIAL receiver description
    │
    ▼
Baseband path, 0x67:4/5 = 0x20              OBSERVED raw bytes; hertz UNKNOWN
    │
    ▼
CAP16 dump                                  FACT of the product path; unchanged by this audit
```

Beside that chain, and not on it: digital BBPLL block `0x66` → `PLL_CLK` 320/480 MHz → CPU / APB. Wi-Fi may not run unless the CPU is on that clock. That does not program `W`.

## 12. FACT

- Digital `PLL_CLK` is 320 or 480 MHz. Wi-Fi and BLE require the CPU to be on that clock. ESP-IDF's digital PLL is regi2c `0x66`, including `I2C_BBPLL_OR_LOCK`.
- The datasheet clock generator produces quadrature 2.4 GHz clocks and contains varactors, dividers, and calibration. It publishes none of the radio register fields.
- The hardware guideline's 40 MHz crystal trim is done by watching a 2.4 GHz TX tone.
- Wi-Fi channel centers in the datasheet are 2412–2484 MHz.
- On the recorded product rows, `W` is `306666`, `313bbb`, `321111`, `306666` for requests 2412, 2437, 2462, 2405. `0x65:0` bit 4 is 0. `0x67:4` and `:5` are `0x20`. `0x62:7` is `0x03`. `0x62:12` is `0x00`.
- `set_chanfreq(2405, 0)` and `set_chanfreq(2412, 0)` left the same word.
- CAP16 does not call `set_rf_freq_offset`.
- A-2026-135 facts listed there stay facts. They are not restated as discoveries of this audit.

## 13. INFERENCE

- The product grid words are the truncating 30 MHz formula applied after the channel map, because the bytes match that formula and the 2405 request matches the 2412 word rather than the 2405 word.
- The offset-path peak shift of about 7 MHz is the same channel step the map uses (2412 versus 2405), seen differentially against a TX of the same ROM class. It is not an absolute calibration.
- eSpDR's `30 MHz = 40 MHz * 3/4` identity explains that planner's algebra. It does not prove the radio PFD is 30 MHz.

## 14. HYPOTHESIS

No new hypothesis. A-2026-135 `C-S3PLL-010` (the ±10–12 MHz edges versus esp-sdr filter code 32) stays open and was not tested again.

## 15. UNKNOWN

- ROM bodies beyond the channel map and the truncating formula already recorded in the pll-probe report. In particular the second argument of `set_chanfreq`, and any rounding not covered by that formula.
- Reference divider and PFD frequency of the radio PLL.
- Feedback-divider implementation: the modulus 65536 is in the reverse-engineered formula, not in a public register description.
- VCO frequency, tuning voltage, and the output-divider ratio in hertz.
- Capacitor code left in `0x62:1` / `0x62:2` after `prepare_rx`.
- Whether any bit is lock, as opposed to "cal done" or "control voltage inside a window" in one reverse-engineered scanner.
- Meaning of `0x63:0 = 0x17` bit by bit, and of `0x65:0` bits other than bit 4.
- Meaning of `0x67:4/5 = 0x20` in hertz, and whether that byte is a filter code on this silicon.
- Absolute RF frequency of the LO.

## 16. REJECTED

- The documented CPU/APB PLL is the 2.4 GHz RFPLL.
- The eSpDR normal or 5/6 formula is the ESP32-S3 specification.
- `0x63` is officially the fractional-N sigma-delta register.
- `0x62:7[1]` or `0x62:12[3:2]` is a proven PLL-lock bit.
- `0x2020` at `0x67:4/5` is a bandwidth in hertz.
- Bit 4 of `0x65:0` being clear means "bit 4 is defined as the current RF mode" for every other bit pattern. The observation is only that it was clear, and that eSpDR/esp-sdr use that one bit as the 5/6 switch.
- The post-return zeros on `0x62`/`0x63`/`0x65` after `set_rf_freq_offset` are a programmed word of zero.
- A 5/6-mode rule "below about 2210 MHz" is a measured S3 lock limit. In the open trees it is a software threshold. It was not remeasured. At 2.4 GHz those policies and the product read all leave the bit clear.
- This audit re-opens the A-2026-134 Zigbee result.

## 17. Open Questions

1. What integer, if any, divides the 40 MHz pin before the radio phase detector, and is 30 MHz that PFD rate or only a term in the reverse-engineered word?
2. What VCO frequency and output ratio produce the LO from that word when the 5/6 bit is clear?
3. Which capacitor code does `rfpll_cap_init_cal` keep, and which bit, if any, means the loop is locked rather than merely inside a voltage window?
4. What do `0x67:4` and `0x67:5` mean on this silicon, in hertz, with a source that is not the esp-sdr menu?
5. After `set_rf_freq_offset` returns, where is the word it computed, given that block `0x63` then reads as zero?

## 18. Recommended Next Investigation

Still not `FREQ_OFF`, and not a CAP16 change.

1. Read `0x62:1` and `0x62:2` immediately after `prepare_rx` on a grid channel, and again after `set_rf_freq_offset`, before any later PHY call. That is the missing capacitor code.
2. Only with an external generator or a counter that is not this chip's TX: one absolute hertz at 2412 and one at 2437. The two-point WLAN centroid already failed as a hertz law.
3. Do not disassemble further until those reads disagree with the truncating formula already on record. A-2026-135's third step was the disassembly. It answered the channel map. It did not answer the reference divider or the VCO hertz.
