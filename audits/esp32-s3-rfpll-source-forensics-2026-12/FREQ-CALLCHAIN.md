# FREQ call chain

Three different chains share the word `FREQ`. They are not interchangeable. 2405 MHz is the example because it is the Zigbee channel label and it is **not** a Wi-Fi channel (`(2405-2412)` is not a multiple of 5, and it is not 2484).

Wi-Fi grid test, copied in both trees:

```
channel = (mhz >= 2412 && mhz <= 2472 && (mhz - 2412) % 5 == 0) || mhz == 2484
```

2437 and 2462 are on that grid. 2405 is not.

## A — product esp-iq, the path A-134 actually ran

| Stage | Source | Function | Input | Transformation | Output | Status |
|-------|--------|----------|-------|----------------|--------|--------|
| 1 | `IqSerialLab` / capture config | host command | `FREQ` integer MHz | stored as `freqMhz` | `uint16` | FACT |
| 2 | `EspSdrCaptureAdapter.cpp` `prepare_rx` | range | `freqMhz` | if `<2400` or `>2484`, replace with 2412 and log | `use` | FACT |
| 3 | same | grid check | 2405 | not a Wi-Fi channel; log and **keep 2405** | `use=2405` | FACT |
| 4 | ROM | `set_chanfreq(use, 0)` | 2405, 0 | closed PHY/ROM | RF LO, contents UNKNOWN | FACT that the call exists; effect UNKNOWN |
| 5 | ROM | `stop_tx_tone(1)`, `rom_pbus_*`, `rom_set_rxclk_en(1)` | — | RX power/clock, TX tone stopped | RX path on | FACT (calls) |
| 6 | ROM | `rom_rx_gain_force(0, 0)` | manual=0 | hardware AGC | gain state UNKNOWN | FACT (call) |
| 7 | `dump_once` | `DUMP_CTRL` `0x60033d5c` | N, rate | see CAPTURE.md | SRAM words | FACT |

There is no stage that computes `W`, writes `0x62`/`0x63`/`0x65`, or calls `set_rf_freq_offset`.

`set_chanfreq` is declared and not defined in this tree. The second argument is the constant `0`. This audit does not assign that constant a bandwidth or mode name.

## B — esp-sdr S3 @ 3ab3b65, `s3_tune`

`receiver.c`:

1. If the cached MHz changed or DC recalibration is stale, `rx_recalibrate(mhz)`.
2. `plan = rx_lo_plan(mhz)`.
3. `channel` is true only when `s3_fofs==0` and the MHz is on the Wi-Fi grid above.
4. `rx_lo_select(false)` — CKGEN 5/6 bit forced off **before** the ROM tune.
5. `set_chanfreq(channel ? mhz : 2412, 0)`.
6. If not `channel`: `set_rf_freq_offset(0, plan.mhz, plan.offset_khz + s3_fofs)`.
7. Later, `prepare_rx` turns RX on and only then `rx_lo_select(plan.alternate)`, then waits 3 ms.

For **2405**, `s3_fofs` default 0:

| Step | Value | Status |
|------|-------|--------|
| `rx_lo_plan` | `alternate=false` because 2405 is not in `[1842, 2210)` | FACT |
| `plan.mhz`, `offset_khz` | 2405, 0 | FACT |
| `channel` | false | FACT |
| ROM calls | `set_chanfreq(2412, 0)` then `set_rf_freq_offset(0, 2405, 0)` | FACT |
| CKGEN after setup | bit clear (normal divider) | FACT |

For **2437** or **2462** with `FOFS` 0: `channel` is true, so only `set_chanfreq(mhz, 0)`. No offset call. This matches the product for those two anchors and **does not** match the product for 2405.

`rx_recalibration.c` S3 branch of `measurement_tune` is `set_rf_freq_offset(0, plan.mhz, plan.offset_khz)` plus `rx_lo_select`. It does not scan a capacitor. The gain-table rebuild is `set_rx_gain_table` (DC/IQ cache), and the comment says the TX-tone IQ step is skipped while bit `0x400` stays set.

Host unit test `tests/test_tuning.py` stubs the ROM and checks the **arguments**, not the silicon. For S3, `s3_tune(2001)` must call the offset stub with MHz 2401 and offset 200 kHz (`2001*1.2 = 2401.2`), and CKGEN must still be the normal-mode value `0x63` during the tune. The alternate bit is applied later.

## C — eSpDR, the only open SDM writer

| Stage | Source | Function | Input | Transformation | Output | Status |
|-------|--------|----------|-------|----------------|--------|--------|
| 1 | `lo_plan.h` | `esp32s3_plan_lo` | Hz + AUTO | mode, then `W` | `sdm_word`, `pll_hz`, `lo_hz` | FACT of this file |
| 2 | `radio.c` | `tune_pll` | plan | CKGEN bit cleared | normal conversion during cal | FACT |
| 3 | `radio.c` | `analog_write` | `W` bytes | `0x63:0=0x07`, bytes at `:3/:4/:5`, then `0x63:0=0x17` | SDM latched | FACT of this writer |
| 4 | `radio.c` | RFPLL restart | `0x62:0` bits 6 and 5 | pulse sequence, poll `0x62:7[1]` | cal-done or fail | FACT of this writer |
| 5 | `radio.c` | capacitor scan | 0..511 | longest run of `0x62:12[3:2]==0` | midpoint code | FACT of this writer |
| 6 | `radio.c` | `reconfigure` | mode | after RX setup, CKGEN bit | 5/6 or normal | FACT |

`analog_write` is `esp_rom_regi2c_write(block, host=1, reg, value)`.

## Where the chain breaks

```
esp-iq FREQ(2405)
    → set_chanfreq(2405, 0)          ← closed ROM; no source in these trees
    → (no 0x63 write visible)
    → DUMP_CTRL
```

The integer formula in [PLL-VCO.md](PLL-VCO.md) is the eSpDR planner. It is not an execution trace of the product. Equating the two is rejected in [REPORT.md](REPORT.md).

## `set_rf_freq_offset` / off-grid

Present on esp-sdr S3. Signature used: `(crystal_or_zero, mhz, offset_khz)`.

| Argument | S3 call site | Status |
|----------|--------------|--------|
| first | constant `0` | FACT. Comment on the pre-5/6 line called it "40 MHz crystal". The classic ESP32 path uses 0/1/2 as a crystal enum instead. The S3 constant is not a crystal measurement. |
| second | `plan.mhz` | integer MHz of the **PLL coordinate**, already scaled by 6/5 when `alternate` |
| third | `plan.offset_khz + s3_fofs` | kHz. `FOFS` command accepts −1000..1000. |

`FOFS` forces the offset path even on a Wi-Fi channel (`s3_tune(2412)` with `FOFS` 100 → offset stub gets 2412 MHz and +100 kHz). That is a host-test FACT about the arguments.

esp-iq does not parse `FOFS` and does not link `set_rf_freq_offset`. Off-grid labels inside 2400–2484 go straight to `set_chanfreq`.

Resolution of the ROM offset argument is 1 kHz **at the API**. Whether the ROM then rounds to the eSpDR step of `30000000/65536` Hz (457.763671875 Hz) is UNKNOWN.

## Stage table (2405)

| Stage | esp-iq product | esp-sdr S3 | eSpDR |
|-------|----------------|------------|-------|
| API MHz | 2405 | 2405 | 2_405_000_000 Hz |
| Divider mode | not touched | normal (not in 1842..2209) | `ESP32S3_LO_NORMAL` (`hz >= 2210e6`) |
| Pre-tune | none | `set_chanfreq(2412, 0)` | CKGEN bit cleared, manual cap off |
| Frequency program | `set_chanfreq(2405, 0)` | `set_rf_freq_offset(0, 2405, 0)` | `W` written to `0x63` |
| VCO scan in this source | no | no | yes, 512 codes |
| Lock bit checked | no | no | yes, `0x62:7[1]` then `0x62:12[3:2]` |
| Command can return OK if PLL missed | yes (dump success only) | yes (`FREQ` replies `OK` after void ROM calls) | no (`ESP_RADIO_PLL_FAILED`) |
