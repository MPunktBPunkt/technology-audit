# Register audit (desk)

```yaml
audit: esp32-raw-iq-modem-capture-2026-11
pin: esp-sdr@3ab3b65
rule: >
  Register *names* are ESPARGOS labels unless Espressif TRM confirms.
  Bit meanings from how-it-works + code; silicon semantics beyond observed
  behavior stay INFERENCE/HYPOTHESIS/UNKNOWN.
```

## ESP32-S3 (primary lab target)

| Reg (ESPARGOS label) | Address | Bits / value used | Function (as coded) | Quelle | Status |
|----------------------|---------|-------------------|---------------------|--------|--------|
| Capture memory | `0x3fcd0000` | 16380 × u32 | SRAM aperture `IQ_BUFFER` | `esp32s3/receiver.c` | `FACT` |
| SRAM owner | `0x600c101c` | `(owner & ~15) \| 4` during dump | Hand bank to dump engine | same | `FACT` (write sequence) |
| Dump control | `0x60033d5c` | en bit31; n[14:0]; rate bits; src/mode; trig19; done18 | Start/wait capture | same + how-it-works | `FACT` usage; field map mostly `FACT` (docs) |
| Lane select | `0x60033d90` | four 6-bit fields | Select internal debug signals; 0..3 = I/Q | same | `FACT` values used; other lanes `UNKNOWN` |

### Dump control field map (from `docs/how-it-works.md`, C3 narrative; S3 shares ctrl addr)

| Bits | Meaning (ESPARGOS) | Status |
|------|--------------------|--------|
| 0–14 | word count | `FACT` (code `\| n`) |
| 15–16 | clock divider / rate | `FACT` used on S3 | 
| 18 | done | `FACT` polled |
| 19 | trigger pulse | `FACT` |
| 20+ | data source / mode (older ESP32/S2/S3) | `FACT` that code sets fields; semantic depth `INFERENCE` |
| 31 | enable | `FACT` |

## Multi-chip table (upstream docs — desk)

Copied from `docs/how-it-works.md` for tracking; each row = `FACT` as *documented in esp-sdr*, not as lab MEASURED:

| Chip | Capture memory | SRAM owner | Dump control | Lane select |
|------|----------------|------------|--------------|-------------|
| ESP32 | `0x3ffe8000` | DPORT `MAC_DUMP_MODE`=3 | `0x60033d90` | `0x60033dc4` |
| S2 | `0x3fff0000` | `0x3f4c10dc` | `0x60033d64` | `0x60033d98` |
| **S3** | `0x3fcd0000` | `0x600c101c` | `0x60033d5c` | `0x60033d90` |
| C2 | `0x3fcc0000` | `0x600c1018` | `0x6004bc04` | `0x6004bc14` |
| C3 | `0x3fcb0000` | `0x600c1020` | `0x60033d5c` | `0x60033d90` |
| C5 | `0x40830000` | `0x60095004` | `0x600a9004` | `0x600a9018` |
| C6 | `0x40840000` | `0x60095004` | `0x600a9004` | `0x600a9014` |
| C61 | `0x40830000` | `0x60095004` | `0x600a9004` | `0x600a9018` |
| H2 | `0x40820000` | `0x60095004` | `0x600a4c04` | `0x600a4c14` |
| S31 burst | `0x2f040000` | — | `0x20109004` | — |

## Open register work

- [ ] Cross-check S3 writes against disassembly / `librftest` (`EVID-IQ-2026-11-29-LIBRF`)
- [ ] Ring-mode `DUMP_CTRL_CIRCULAR` / write-index reg addresses from `ring_capture` + chip headers
- [ ] Default reset values: `UNKNOWN` (not in public TRM for these blocks)
