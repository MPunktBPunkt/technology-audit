# Phase 3 — Flash & boot

```yaml
phase: 3
port: /dev/ttyACM0
baud: 2000000
```

## Flash

```text
esptool --chip esp32s3 --port /dev/ttyACM0 --baud 921600 write-flash @flash_args
```

Result: all three images verified (`FLASH.log`). Hard reset via RTS.

## Boot / protocol

| Probe | Reply |
|-------|-------|
| `INFO` | `S3SDR 6 burst 16380` |
| `VERSION?` | revision `3ab3b65…`, profile `esp32s3`, build `2026-11-16T22:19:04Z` |
| `TRANSPORT?` | `TRANSPORT UART 2000000` |
| `CAPS` | includes `SPEC SPECN SPECCAPS … RING …` |
| `LIMITS?` | rates 80/40/16e6; bits 8,10 |

**BOOT_OK / FIRMWARE_VERSION / TARGET / FLASH_RESULT / SERIAL_OK** = PASS.
