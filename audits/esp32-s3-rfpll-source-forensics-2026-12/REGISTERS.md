# Registers touched by the open S3 sources

Addresses below are the constants in the cited file. "Meaning" is only what that write does in that file. There is no Espressif TRM section for these analog blocks in the trees that were read. A C5/C6 header is not used as a substitute.

Host for every eSpDR `analog_write` is `1` (`esp_rom_regi2c_write(block, 1, reg, value)`). esp-sdr S3 `rx_lo_write` is `rom_chip_i2c_writeReg(block, host=1, reg, value)`.

## `0x63` sigma-delta — eSpDR only

| Register | Field | Bits | Write | Value | Meaning in that source | Reset/default | Status |
|----------|-------|------|-------|-------|------------------------|---------------|--------|
| `0x63:0` | whole byte | 7:0 | `tune_pll` first | `0x07` | written before the three `W` bytes | not read back | FACT of eSpDR |
| `0x63:3` | `W` high | 7:0 | `tune_pll` | `word >> 16` | byte 2 of the 24-bit word | — | FACT |
| `0x63:4` | `W` mid | 7:0 | `tune_pll` | `word >> 8` | byte 1 | — | FACT |
| `0x63:5` | `W` low | 7:0 | `tune_pll` | `word` | byte 0 | — | FACT |
| `0x63:0` | whole byte | 7:0 | `tune_pll` last | `0x17` | written after the bytes | — | FACT of the sequence, not of a datasheet name |

No other tree in this audit writes `0x63`.

## `0x62` RFPLL

| Register | Field | Bits | Who writes it on S3 | Sequence | Meaning in source | Status |
|----------|-------|------|---------------------|----------|-------------------|--------|
| `0x62:0` | bit 6 | 6 | eSpDR `tune_pll` | set, later cleared | around the cal restart | FACT of eSpDR. Not written by esp-sdr S3 or esp-iq. |
| `0x62:0` | bit 5 | 5 | eSpDR | clear, then set, between the bit-6 edges | cal restart | FACT of eSpDR |
| `0x62:1` | cap low | 7:0 | eSpDR scan | `cap & 255` | VCO code low byte | FACT of eSpDR. S2 writes the same byte. S3 esp-sdr does not. |
| `0x62:2` | cap bit 8 | 4 | eSpDR | `(cap>>8)<<4` masked with `0x10` | ninth capacitor bit | FACT of eSpDR. Same bit on S2. |
| `0x62:7` | bit 1 | 1 | eSpDR reads | poll up to 100×20 µs | cal-done flag for that function | FACT as a poll. Not a proof it means "RF locked to 1 ppm". |
| `0x62:11` | bit 6 | 6 | eSpDR | `0x40` to enter manual cap, restored on scan fail | manual capacitor | FACT of eSpDR |
| `0x62:12` | bits 3:2 | 3:2 | eSpDR reads | `(reg>>2)&3 == 0` accepted | "inside window" for that scanner | FACT of the compare. esp-sdr `docs/rx-controls.md` says the same bits are a voltage window and that the firmware does **not** report them as lock, because some chips still received outside the window. That sentence is a multi-chip lab note, not an S3 register dump from this audit. |

esp-iq and esp-sdr S3: **zero** writes to `0x62` in the open S3 sources. If the ROM writes them, they are inside `set_chanfreq` / `set_rf_freq_offset` and were not recovered here.

## `0x65` CKGEN

| Register | Field | Bits | Who | Write | Meaning in source | Status |
|----------|-------|------|-----|-------|-------------------|--------|
| `0x65:0` | mask `0x10` | 4 | eSpDR and esp-sdr `rx_lo_select` | OR in for 5/6, AND out for normal. Other bits preserved. | eSpDR comment: on the PHY they tested, `0x63` becomes `0x73`. The unit test seeds `0x63` and expects the bit to move. | FACT of both writers. The numeric reset `0x63` is what those tests assume, not a value read off the A-134 board. |
| host | `1` on S3 | — | both | — | classic ESP32 uses host **4** for the same block. Do not copy the S3 host onto the original ESP32. | FACT |

C2/C6 in esp-sdr use a **different** selector: block `0x62`, reg 16, mask `0x08`. That is not the S3 map.

## Dump and owner (S3, both esp-sdr and esp-iq)

| Address | Bits used by the snapshot | Write | Status |
|---------|---------------------------|-------|--------|
| `0x60033d5c` | 31 run; 19 trigger pulse; 18 done (read); 16 → 16 MS/s; 15 → 40 MS/s; 14:0 = N on the one-shot path | `dump_once` / `capture` | FACT. See CAPTURE.md for the bit-14 overlap with circular mode. |
| `0x60033d90` | four 6-bit lanes: 0,1,2,3 | before the dump | FACT as the values written. "I and Q" is the upstream name for lanes 0..3 (`how-it-works.md` plus both call sites). |
| `0x600c101c` | low nibble; snapshot sets `4` | owner of the dump bank | FACT |
| `0x3fcd0000` | 16380 words used; bank is 64 KiB | IQ buffer | FACT |

eSpDR names the same dump block and adds `DUMP_CTRL` bits 0..15 as "ring length", `DUMP_CTRL_CIRCULAR = 0x00024000`, `DUMP_CTRL_16MSPS = bit 16`. It does not define a separate bit-15 "40 MS/s" constant. esp-sdr's bit 15 = 40 MS/s is in `receiver.c` and is the encoding the product copied. Both can be true of different modes: bit 15 as a one-shot rate bit, and bit 14 inside the circular-mode constant. They are not a contradiction until someone writes N and the circular constant in the same word. The one-shot path never sets the circular constant.

## Playback versus dump

| Address | Tree | Role | Status |
|---------|------|------|--------|
| `0x60033d64` | esp32-iq-tx `PLAY` | IQ playback start | FACT. Not used by esp-iq CAP16. |
| `0x60033d5c` | RX dump | capture control | FACT. Different register from `PLAY`. |
| `0x60006040`, `0x60006044`, `0x6000604c` bit 18 | esp32-iq-tx | cleared before playback. Comment: "three explicit NCO clears". esp-iq lab `PEEKNCO` reads the same three addresses. | FACT that those bits are cleared and peeked. The bit's vendor name is the comment, not a TRM quote. |

## Bandwidth registers

| Address | Who writes on S3 | Value | Status |
|---------|------------------|-------|--------|
| `0x67:4` and `0x67:5` | esp-sdr only if `rx_filter >= 0` | `(saved & ~63) \| dcap` | FACT. Default `rx_filter = -1` does not write. |
| `0x67` regs 4/5 or 6/7 | eSpDR `set_width` path | 6-bit filter codes, pair selected by width 20 vs 40 | FACT of eSpDR. Not the product. |
| `FE_WIDTH_REG 0x60006100` bits 16..21 | eSpDR `set_width` | `0x00120000` if width 40, else clear | FACT of eSpDR. |

No official S3 RFPLL TRM was in these repositories. The field meanings above stay at "what this function writes".
