# PROTOCOL — Minimal Host Subset

```yaml
audit: esp32-iq-capture-2026-11
source: ESPARGOS/esp-sdr docs/protocol.md @ 3ab3b65
```

Line protocol: ASCII commands `\n`-terminated; one text reply; some replies followed by binary.

## Required commands (v1)

| Cmd | Reply | Use |
|-----|-------|-----|
| `SYNC <nonce>` | `SYNC <nonce>` | After port open / reset |
| `INFO` | e.g. `S3SDR 6 burst 16380` | Sanity |
| `VERSION?` | JSON | Pin check |
| `TRANSPORT?` | `TRANSPORT USB\|UART …` | Log interface |
| `FREQ <MHz>` | OK / ERR | Center |
| `LIMITS?` | JSON rates/bits | Validate rate codes |
| `CAP16 <samples> <rate>` | see below | Primary capture |
| `RELEASE` | `OK` | Drop lease |

## CAP16 response

```text
DATA <samples> <crc32-hex> <capture-microseconds>
```

followed by exactly `samples * 2` bytes (int8 I, int8 −Q per sample).

- CRC32: zlib polynomial over payload bytes  
- Rate codes: 0=80, 1=40, 2=20, 3=10, 4=8, 5=4, **6=16**, 7=32, … (see upstream table)  
- Q is **negated on the wire** — host must undo when forming standard complex

## Explicitly deferred

`CAP20`, `SPEC`/`SPC1`, `IQS`, streaming firmwares — optional later.
