# Report — FREQ to RF on the ESP32-S3

Desk forensics, 2026-12-03. Pins and files: [SOURCE-MATRIX.md](SOURCE-MATRIX.md). No new RF capture.

The chain the brief asked for is real in **one** tree and stops at a ROM call in the tree that was measured.

```
eSpDR (open)                         esp-iq (A-134 product)
FREQ Hz                              FREQ MHz
  → esp32s3_plan_lo → W                → set_chanfreq(mhz, 0)     ← chain breaks
  → 0x63 SDM bytes                     → PBUS RX
  → 0x62 cal + 512-code VCO scan       → DUMP_CTRL
  → CKGEN 0x65:0[4] if below 2210      → CAP16
  → RX setup
  → CAP engine
```

esp-sdr S3 sits between them: it has the CKGEN bit and `set_rf_freq_offset`, and it still does not compute `W`.

## Contradictions

| A | B | Resolution |
|---|---|------------|
| esp-sdr README / `rx-controls.md`: 5/6 below 2210, credit eSpDR | `rx_lo.h` scales by 6/5 and toggles `0x65:0[4]`; it does not write `0x63` | The docs describe the **policy**. They do not claim the SDM writer was copied. Commit `9cfc5e0fbf` matches that smaller change. |
| eSpDR docs: `0x63` → `0x73` for 5/6 | That is a full-byte example if the other bits are `0x63` | Code preserves unrelated bits and only forces mask `0x10`. The example is a test seed, not a required reset. |
| "13–69 MHz S3 bandwidth" | Table of codes in `rx_bandwidth.h` | Menu, not the live filter. esp-iq writes none of them. |
| `how-it-works.md`: bits 0–14 are the sample count | eSpDR comment: bits 0–15 are the ring length; circular mode sets bit 14 | One-shot N=16380 leaves bit 14 clear. Circular mode uses bit 14 as part of `0x24000`. Not two meanings in the same write. |
| Product `FREQ 2405` vs upstream `FREQ 2405` | `set_chanfreq(2405)` vs `set_chanfreq(2412)` + `set_rf_freq_offset(0,2405,0)` | Both are in the source. They are different calls. Silicon equality is UNKNOWN. |
| Deleted esp-sdr comment: lock 2196–2806 MHz | eSpDR constants: 2210–2790 MHz | Different notes. Neither was remeasured here. |
| A-134 BB centroid ≈ −0.1 MHz at 2462 | eSpDR residual at 2462 is −31 Hz | The centroid is of a 13–19 MHz WLAN lobe. It does not confirm or refute `W`. |

## Q1 — What happens at FREQ(2405) on the product?

`prepare_rx` keeps 2405 (it is inside 2400–2484 and not a Wi-Fi channel), calls `set_chanfreq(2405, 0)`, stops the TX tone, turns RX PBUS and the RX clock on, waits 3 ms, forces AGC manual=0. Then `dump_once` writes `DUMP_CTRL`. No `W`, no `0x62`, no `0x63`, no `0x65`.

Upstream esp-sdr, same number: `set_chanfreq(2412, 0)` then `set_rf_freq_offset(0, 2405, 0)`, CKGEN left in normal mode. That path is not in the product.

## Q2 — Which registers are written?

Visible in the product: `0x60033d5c`, `0x60033d90`, `0x600c101c`, plus whatever ROM `set_chanfreq` writes. The analog blocks are not written by open product code.

Visible in eSpDR only: `0x63:0/3/4/5`, `0x62:0/1/2/11`, read `0x62:7` and `0x62:12`, then `0x65:0[4]`.

## Q3 — How is the PLL word calculated?

In eSpDR, as integer arithmetic in `lo_plan.h` (see [PLL-VCO.md](PLL-VCO.md)). In the product, **not in source**. Status of the ROM formula: UNKNOWN.

## Q4 — What is W?

In eSpDR, the 24-bit sigma-delta word

```
W = round(f_Hz × 65536 / step) − 32 × 65536
```

with `step` 30 MHz (normal) or 25 MHz (5/6). One normal step is 457.763671875 Hz. For 2405 MHz the planner yields `W = 0x302aab` and a coordinate 153 Hz above 2405 MHz. That number was not written by the firmware that produced the A-134 dumps.

## Q5 — What does the 5/6 divider do?

It is CKGEN `0x65` host 1, register 0, bit 4. esp-sdr sets it only for requests in 1842..2209 MHz, after RX setup, having first programmed a PLL coordinate at 6/5 of the request. eSpDR does the same policy with an explicit `W` for the unscaled LO and a 25 MHz step. At 2405 MHz both policies leave the bit clear. esp-iq never writes it. Provenance of the bit and the 6/5 scale into esp-sdr: commit `9cfc5e0fbf` the same day as eSpDR `f279bf8`. Provenance into esp-iq: not taken.

## Q6 — Which VCO frequency results?

No open S3 function converts `W` or `set_chanfreq` into a VCO hertz value. eSpDR's `pll_hz` is the **normal-mode PLL coordinate** (2405.000153 MHz for a 2405 MHz request), not a separately measured VCO tank frequency. VCO hertz: UNKNOWN.

## Q7 — How does the capacitor calibration work?

Fully, only in eSpDR `tune_pll` and, on other chips, in esp-sdr S2 `pll.h`. Scan 0..511, 20 µs, accept `0x62:12[3:2] == 0`, keep the middle of the longest run, restore the old fields if none lock. The S3 product and esp-sdr S3 do not contain this loop. Whether the ROM runs an equivalent scan: UNKNOWN.

## Q8 — What does a successful PLL lock mean?

In eSpDR: cal-done bit `0x62:7[1]`, then at least one capacitor code inside the window, then the CKGEN bit reads back. Failure returns `ESP_RADIO_PLL_FAILED`.

In esp-sdr S3 and esp-iq: nothing. `FREQ` / `prepare_rx` succeed without reading `0x62`. A later dump only proves the dump engine stored non-marker words. esp-sdr's own rx-controls note says those window bits are not reported as lock, because reception and the window have disagreed on some chips. So "API OK" ≠ "LO is the requested frequency".

## Q9 — How does FREQ relate to the actual RF LO?

On the product, `FREQ` is the integer MHz argument of `set_chanfreq`, clamped to 2412 outside 2400–2484. On a Wi-Fi channel, esp-sdr does the same. Off-grid, esp-sdr does not: it parks the channel call on 2412 and passes the requested MHz to `set_rf_freq_offset`. Absolute hertz equality is UNKNOWN. The two WLAN anchors (2437, 2462) show energy near baseband 0 and support channel-level agreement only. They do not identify `W`.

## Q10 — Which BANDWIDTH is actually active?

UNKNOWN. esp-iq never writes `0x67:4/5`. esp-sdr's default is "leave the PHY value". The 13–69 MHz list is a calibration menu, applied only after `BANDWIDTH` or `LPF`.

## Q11 — Why might the observed RX bandwidth be only about ±10–12 MHz?

Not the sample rate, not CAP16's 8-bit pack, and not the 5/6 divider. The analog code table can be that narrow (code 32 ≈ 21 MHz full width, code 48 ≈ 16). The live code was not read, so "PHY-auto left a mid code" stays a hypothesis. Phase 2H's ±2 MHz Zigbee offset sits inside the measured passband either way; this forensics does not reopen that miss as a bandwidth miss.

## Q12 — Why is CAP16 limited to N=16380?

The constant is in source (`IQ_WORDS`, `IQ_CAP16_MAX_SAMPLES`). The bank is 16384 words. 16380 is not the maximum of the 15-bit count field. Bit 14 is also part of the circular-mode constant, so a one-shot count of 16384 would set a bit the ring uses as a flag; 16380 avoids that, and so would 16383. The extra margin of 3 is unexplained in the S3 comments. It is a software cap, not a second hardware aperture.

## Q13 — What is CAP20?

A packer. Low 20 bits of each dump word, two samples per five bytes, LSB-first as in `pack_iq`. Upstream `CAP16` is that capture packed with `pack_iq8` instead. Not 20 MS/s. Same maximum N. Not in the product.

## Q14 — Can a ring or multi-dump lengthen the aperture?

Repeated CAP16: more observation time, with gaps (re-arm, and upstream `RXRUN` even delays 1 tick). Upstream ring: gapless units of 16384 pairs, at most three banks per `RINGCAP` (about 3.07 ms at 16 MS/s), and only while the CPU keeps up. The product reserves the three banks and does not run the ring. CAP20 does not help.

## Q15 — Where does RX end and TX/NCO begin?

RX ends at `DUMP_CTRL` `0x60033d5c` and `pack_iq8`. TX begins at `PLAY` `0x60033d64`, the three NCO-bit clears, `rom_dac_rate_set`, and `esp_phy_wifi_tx_tone`. They meet at the shared ROM `set_chanfreq` and the shared SRAM bank `0x3fcd0000`, not at the NCO word. The `.89` tone is not an independent RX-LO anchor.

## Classification

| Thema | FACT | INFERENCE | HYPOTHESIS | UNKNOWN | REJECTED |
|-------|------|-----------|------------|---------|----------|
| FREQ semantics | Product: MHz into `set_chanfreq` in 2400–2484. Upstream grid vs offset split. | — | — | Second argument of `set_chanfreq` | FREQ is already a calibrated hertz LO |
| FREQ→PLL | Call sites and the eSpDR integer planner | — | — | ROM body | eSpDR `W` was what A-134 wrote |
| 5/6 mode | Bit, 6/5 scale, thresholds, esp-iq omits it, off at 2.4 GHz. Commit `9cfc5e0fbf` adds that mechanism and credits eSpDR | — | — | Silicon ratio on this board (not remeasured) | 5/6 explains the ±12 MHz passband |
| Sigma-delta | eSpDR byte order and `W` | — | — | ROM uses the same `W` | — |
| VCO | No hertz figure in S3 open code. eSpDR `pll_hz` is the PLL coordinate | — | — | Tank frequency | — |
| Capacitor calibration | eSpDR and S2 scans; absent on S3 open path | — | ROM may scan inside `set_chanfreq` | Whether it does, and the code it keeps | S2/C61 scan is the S3 product behavior |
| PLL lock | Product does not read it. eSpDR fail path exists | API OK ≠ LO correct | — | Lock bit meaning vs actual RF on this S3 | Dump OK proves the LO |
| BANDWIDTH | Product writes none. Table is a menu | — | Mid-table code matches the measured width | Live `0x67` value | "S3 bandwidth is 13–69 MHz" as the current setting |
| DUMP_CTRL | Bits 31, 19, 18, 16, 15 and the count | Bit 14 kept clear on purpose | — | Why 16380 not 16383 | — |
| CAP16 | 8+8 from bits 9:2 and 19:12, N≤16380, rates 0/1/6 | — | — | — | CAP16 means 16 MS/s |
| CAP20 | 10+10 pack, same N | — | — | — | 20 MS/s; longer aperture |
| RX/TX separation | Different control registers; shared `set_chanfreq` symbol | Loopback cancels a shared LO error | — | — | NCO word calibrates RX LO |
| Absolute RF | Channel-level BB≈0 at 2437 and 2462 (prior FACT) | — | Crystal-ppm reading of the 2462 centroid | Global hertz law; off-grid ROM vs `set_chanfreq(2405)` | Two-point affine as the PLL formula |

## Open, in order

1. Read `0x63:3/4/5`, `0x62:12`, `0x65:0`, `0x67:4/5` after the product's `prepare_rx(2405)` and after a grid `set_chanfreq(2437)`.
2. One external CW, two call paths: product `set_chanfreq(2405)` versus esp-sdr `set_rf_freq_offset(0, 2405, 0)`.
3. Only if those disagree with `lo_plan.h`, disassemble the S3 ROM copies of `set_chanfreq` and `set_rf_freq_offset`.

## Silicon follow-up (esp-iq FW 0.3.2)

All three steps were run on the product RX. Evidence: `esp-iq` `docs/evidence/phase18-a134-slzb-iq/pll-probe/`.

Product `set_chanfreq(2405)` wrote W=`306666`, the 2412 word, on both I2C hosts. Product `set_chanfreq(2437)` wrote W=`313bbb`, one count under `lo_plan.h` round and equal to truncation. CKGEN bit 4 was clear. `0x67:4/5` read `0x20` (table code 32) on hosts 0 and 1. `0x62:12` was `00`, `0x62:7` was `03`.

The same CW (TX `FREQ 2412` plus a +500 kHz IQ tone) peaked at +508 kHz on the product path and at +7.504 MHz on `set_chanfreq(2412)` + `set_rf_freq_offset(0, 2405, 0)`. Difference 6.996 MHz. After the offset call, blocks `0x63`/`0x62`/`0x65` read as 0 while `0x67` still read `0x20`; that zero image is not a PLL word of zero.

Disassembly of `libphy.a` `phy_rfpll.o` (core 3.3.11) and ROM `rom_chan_to_freq` (`0x40035e3c`): `set_chanfreq` reduces the argument to an int8 channel before the SDM write, and `rom_chan_to_freq` maps an illegal channel to 2412. `set_rf_freq_offset` calls `rfpll_set_freq` with the megahertz value. For crystal selector 0 the word is `trunc(f_Hz * 65536 / 30000000) - 32*65536`. Absolute hertz remains unknown; the TX is the same ROM class.

## Silicon follow-up (held-on air, esp-iq FW 0.3.6)

Evidence: `esp-iq` `docs/evidence/phase18-a134-slzb-iq/rfpll-vco-calibration/AIR-HOLD.md`, run 2026-12-04T06:06:18Z. Receiver `.89` only. A classic-ESP32 softap on channel 1 stayed on for 30 product captures and 30 offset captures. No ON/OFF pairing. `.88` was not opened.

Every valid product capture read W=`306666` and cap code 220 (`0x62:1=dc`). Every valid offset capture read W=`302aaa` and cap code 224 (`0x62:1=e0`), with the edge 220 → 224. Quiet offset captures already had cap 224. Five captures were `ERR incomplete` with W=`000000`. One offset capture timed out with no register line.

The pre-registered question, a reproducible air shift of the offset path relative to the product path, is not met. Of the offset captures above the frozen RMS cut, four of the loudest sit in ±2 MHz (fractions 0.793 to 0.999) and four sit in +4…+8 MHz (fractions 0.487 to 0.527, ±2 fractions 0.033 to 0.085). Both groups have the same W and the same cap code. The median peak of those signal-bearing offset captures is −0.46 MHz. The median centroid is +1 kHz. Absolute hertz remains unknown. `302aaa` is not a measured 2405 MHz. Cap 224 is not shown to be an optimal VCO code.

## Bounds on the long PLL description (2026-12-04)

A description that stops at the FW 0.3.2 CW, or that treats the eSpDR capacitor scan as the observed S3 behavior, is only partly current.

Still FACT:

- The documented system BBPLL (320/480 MHz) is not the 2.4 GHz RFPLL. Espressif does not publish a TRM field map for blocks `0x62`, `0x63`, `0x65`, or `0x67`.
- The eSpDR normal formula is `30 MHz × (32 + W/65536)`, one step 457.763671875 Hz. Its rounded word for 2405 MHz is `0x302aab`. The ROM truncating formula yields `0x302aaa`. Product `set_chanfreq(2405)` writes `0x306666`.
- CKGEN `0x65:0` bit 4 is clear on the measured 2.4 GHz rows. The 5/6 mode does not explain that passband.
- CAP16 is the 8+8 pack. Rate code 6 is 16 MS/s. CAP20 is the 10+10 pack, not 20 MS/s. `N=16380` is the software cap. `16380/16e6 = 1.02375 ms` is arithmetic.
- At the sampled endpoints, `0x62:12` is `00` (bits 3:2 are 0) and `0x62:7` is `03` (bit 1 set). That matches the eSpDR window test's zero. It is not a lock to a requested hertz.
- One CW, TX `FREQ 2412` plus a +500 kHz tone, N=4096, bin 3906.25 Hz: peaks +507812.5 Hz and +7503906.25 Hz. The lower peak is that tone, two bins high. The difference is one bin under 7 MHz. The register image after that offset call was blank, not `302aaa`.

Not current:

- That single CW is not a reproducible +7 MHz air shift. The held-on softap series above already falsifies that reading.
- The 0..511 capacitor walk is eSpDR source, and the PHY blob contains `rfpll_cap_init_cal`. The walk was not sampled. The observed endpoints are cap 220 and cap 224.
- The next step is not more ROM disassembly, not an eSpDR code sweep, not a Zigbee search, not a 1 MHz `FREQ` map, and not opening `.88` for a board swap.

The standing summary is `esp-iq` `docs/evidence/phase18-a134-slzb-iq/rfpll-vco-calibration/STAND.md`. A baseband spectrum can be taken and drawn from the CAP16 dump. It is trustworthy on the product path only when the softap burst is inside the 1.024 ms window. The offset path is not a proven 2405 MHz receiver: the same `302aaa` / cap 224 line carries both a near-DC image and an upper-band image. No lab command tunes once and then dumps without retuning. No absolute-hertz source is connected.
