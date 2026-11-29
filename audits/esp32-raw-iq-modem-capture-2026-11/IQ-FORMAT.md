# I/Q word format (desk)

```yaml
audit: esp32-raw-iq-modem-capture-2026-11
pin: esp-sdr@3ab3b65
```

## Raw 32-bit dump word (ESPARGOS)

```
 31        28 27                20 19                10 9                 0
┌────────────┬────────────────────┬────────────────────┬────────────────────┐
│  (unused)  │  gain index (8 b)  │   Q (10-bit signed) │   I (10-bit signed) │
└────────────┴────────────────────┬────────────────────┴────────────────────┘
```

| Field | Bits | Encoding | Status |
|-------|------|----------|--------|
| I | 9:0 | two's complement 10-bit | `FACT` docs |
| Q | 19:10 | two's complement 10-bit | `FACT` docs |
| gain index | 27:20 | AGC/manual index (H2 special-case noted upstream) | `FACT` docs; H2 mapping `UNKNOWN` detail |
| unused | 31:28 | — | `FACT` docs |

Source: `docs/how-it-works.md`.

## Host export formats

| Command | Payload | Status |
|---------|---------|--------|
| `CAP` | raw 32-bit words | `FACT` protocol/code |
| `CAP20` | packed 20-bit I/Q (full 10+10) | `FACT` |
| `CAP16` | upper 8 bits of I and Q (signed 8-bit pair) | `FACT` (`burst_commands.h`) |

## Lab validation checklist (pending)

- [ ] Capture known DC / tone → verify I/Q bitexact vs expected packing
- [ ] Endianness of multi-byte host frames (LE per spectrum/IQS docs)
- [ ] DC offset / clipping observation on our S3
- [ ] Conjugate / fs/4 mode 2 behavior if used

Until then: layout is **upstream FACT**, bitexact on our silicon = `UNKNOWN`.
