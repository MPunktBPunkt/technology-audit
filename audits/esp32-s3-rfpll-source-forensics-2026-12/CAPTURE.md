# CAP16, CAP20, DUMP_CTRL, aperture

Verified against `burst_capture.h`, `burst_commands.h`, `esp32s3/receiver.c`, `ring_capture.h`, and `EspSdrCaptureAdapter.cpp`. The earlier A-134 source audit matches these files. Nothing below quietly replaces a measurement fact.

## Rates

| Code | `DUMP_CTRL` bits in the S3 one-shot | Rate the sources name | Product |
|------|--------------------------------------|----------------------|---------|
| 0 | neither 15 nor 16 | 80 MS/s | accepted |
| 1 | bit 15 | 40 MS/s | accepted |
| 6 | bit 16 | 16 MS/s | accepted |
| other | — | `ERR rate` / `IQ_ERR_BAD_RATE` | rejected |

Comment in `receiver.c`: bit 15 halves 80 to 40; bit 16 selects the 16 MS/s path; no software resampling. The product copies those two bits.

`16 MS/s` and `N=16380` → `16380 / 16e6` = **1.02375 ms**. That is arithmetic on the two source constants, not a new measurement.

One-shot control word:

```
ctrl = 0x80000000 | rate_bits | n
```

then write `ctrl`, `ctrl | (1<<19)`, `ctrl`, and wait for bit 18 or 20 ms.

## Word layout the packers actually use

`pack_iq8` (CAP16):

```
I wire = (word >> 2) & 255     /* bits 9:2 */
Q wire = (word >> 12) & 255    /* bits 19:12 */
```

No negation in the packer. The host contract `Q_math = -Q_wire` is unchanged and is not re-derived here. The packer copies the Q byte as stored.

`pack_iq` (CAP20): keeps the low 20 bits of each word. Two samples become five bytes, little-endian inside each 20-bit field:

```
p[0] = a
p[1] = a >> 8
p[2] = (a >> 16) | (b << 4)
p[3] = b >> 4
p[4] = b >> 12
```

An odd tail writes three bytes. `packed_size = (n*20+7)/8`.

| Claim | Status |
|-------|--------|
| CAP16 is 8+8, upper bits of a 10-bit I and a 10-bit Q | FACT (shifts by 2 and 12) |
| CAP20 is 10+10 packed, LSB-first in that byte order | FACT |
| CAP20 is 20 MS/s | REJECTED. No rate constant equals 20. Rate codes stay 0/1/6. |
| CAP20 allows a larger N | REJECTED. Same `n <= IQ_WORDS` check. `CAP16` is rewritten to `CAP20` and then packed with `format 16`. |
| CAP20 lengthens the aperture | REJECTED. Aperture is `N / sample_rate`. Format only changes the bytes on the wire. |

## Why N max is 16380

| Fact | Source |
|------|--------|
| Snapshot buffer pointer | `0x3fcd0000` |
| Region reserved on S3 | `0x3fcb0000 .. 0x3fce0000` (192 KiB, three 64 KiB banks) |
| One bank | 64 KiB = **16384** words of 32 bits |
| `IQ_WORDS` | **16380** |
| `RING_PAIRS` | **16384** |
| Minimum N | 256 |

16380 is a software ceiling shared by the S3, C3, C5, C6, C61, H2, and S31 burst targets (`#define IQ_WORDS 16380u` or `MAX_SAMPLES`). The original ESP32 target uses `CAPACITY 16384`. So 16380 is not an S3-only hardware decode of a bitfield: the 15 low bits of `DUMP_CTRL` can hold 16384 (`bit 14`).

Bit 14 is also set by `DUMP_CTRL_CIRCULAR` (`0x00024000` = bit 14 + bit 17). eSpDR's comment calls bits 0..15 the ring length and uses that circular constant for a 16384-pair ring. Keeping the one-shot count **below 16384** leaves bit 14 clear, so a count cannot be mistaken for that flag. 16383 would already do that. The extra three counts (16380 vs 16383) are **not explained** by a comment in the S3 file. S2's docs do say that chip leaves four overrun canaries; the S3 snapshot path does not. Its marker `0xa5a0055a` is written into the N words themselves, not into four words past N.

| Question | Answer | Status |
|----------|--------|--------|
| Hardware bank | 16384 words | FACT |
| Software one-shot max | 16380 | FACT |
| Hard bitfield max | not 16380; 15 bits hold 32767, and 16384 fits in bits 14:0 | FACT |
| Why minus 4 rather than minus 1 | no S3 comment | UNKNOWN |
| Header inside the 16380 | no. The `DATA` header is a separate serial line. The words are samples. | FACT |

## Multi-dump and the ring

| Mechanism | Gapless? | Bound | In esp-iq? |
|-----------|----------|-------|------------|
| Another `CAP16` | no. The product re-arms, and the upstream `RXRUN` loop even `vTaskDelay(1)` between captures. Transfer and re-arm are dead time. | each piece ≤ 16380 | the product can repeat captures; it does not hide the gap |
| `RXRUN` | no, comment: "separate captures, with RF gaps during each transfer" | ≤ 1000 repeats, still ≤ 16380 each | not ported |
| `RING` / `RINGCAP` | yes, if the CPU switches banks before the writer laps. `ring_capture.c` checks sentinel continuity and counts `abandoned` when it falls behind. | one `RINGCAP` request: 1..3 banks × up to 16384 pairs. Three banks × 16384 / 16 MS/s ≈ 3.07 ms of raw IQ, then that command ends. | **not ported**. The product reserves `0x3fcb0000..0x3fce0000` but the snapshot only hands bank nibble `4` (`0x3fcd0000`) to the engine. |
| `IQS` / `SPEC` | continuous in the sense that the ring keeps running for `duration_ms` | decimated IQ or FFT bins, not a longer CAP16 record | not ported |

Stage-2 can lengthen **observation time** by repeating dumps. It cannot lengthen a **single** CAP16 record past 16380 by switching to CAP20. A gapless extension exists upstream as the three-bank ring, and it is bounded by those banks plus the requirement that processing keeps up. It is not an unlimited aperture, and it is not in the product.

## Capture matrix

| Feature | Source fact | Register / API | esp-iq today | Status |
|---------|-------------|----------------|--------------|--------|
| rate 0/1/6 | 80/40/16 MS/s | `DUMP_CTRL` bits 15, 16 | used | FACT |
| CAP16 | upper 8 of 10, I then Q wire | `pack_iq8` | used | FACT |
| CAP20 | 20-bit pack | `pack_iq` | absent | FACT |
| N≤16380 | software cap, bank 16384 | `IQ_WORDS`, `IQ_CAP16_MAX_SAMPLES` | enforced | FACT |
| Ring | 16384 × 3 banks, gapless if kept up | `0x60033d5c` circular constant, owner nibble | absent | FACT |
| `FOFS` | ±1000 kHz into the ROM offset | not a dump bit | absent | FACT |
