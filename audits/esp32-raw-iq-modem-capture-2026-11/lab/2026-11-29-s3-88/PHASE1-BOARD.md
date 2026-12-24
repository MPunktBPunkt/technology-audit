# Phase 1 — Board identification

```yaml
audit: esp32-raw-iq-modem-capture-2026-11
phase: 1
timestamp: 2026-11-29T00:50:00+01:00
host: DebianCursor (lab)
```

## Result

| Field | Value | Status |
|-------|-------|--------|
| Lab label | ESP32-S3 **.88** (YD-ESP32-S3 class; dual USB-C per prior inventory) | `FACT` (lab convention + USB topology) |
| Chip | **ESP32-S3** (QFN56) revision **v0.1** | `MEASURED` (esptool) |
| Features | Wi-Fi, BT 5 (LE), Dual Core + LP, 240 MHz, **Embedded PSRAM 2 MB** (AP_3v3) | `MEASURED` |
| Crystal | 40 MHz | `MEASURED` |
| MAC | `68:b6:b3:29:33:9c` | `MEASURED` |
| Flash | Manufacturer `20`, Device `4017`, **8 MB**, quad, 3.3 V eFuse | `MEASURED` |
| COM UART | `/dev/ttyACM0` — USB VID:PID **`1a86:55d3`** QinHeng “USB Single Serial”, serial `54CE026242` | `MEASURED` |
| Native USB JTAG/serial | Bus 004 Dev — VID:PID **`303a:1001`** Espressif “USB JTAG/serial debug unit”, serial `68:B6:B3:29:33:9C` (= same MAC); tty was `/dev/ttyACM1` (may disappear after COM-port reset) | `MEASURED` |
| Non-target on hub | `/dev/ttyUSB0` — `10c4:ea60` CP2104 → **ESP32 classic** MAC `c8:c9:a3:cb:7b:08` — **do not flash** | `MEASURED` |

## Tooling

- `esptool` v5.6.0 via PlatformIO penv
- Commands: `chip-id`, `flash-id`, `read-mac` on `/dev/ttyACM0`

## Notes

- Same physical S3 appears as CH343 COM + Espressif native USB (MAC match).
- After `esptool` hard-reset via ACM0, ACM1 may need re-plug/re-enum for native USB tests (SPEC/IQS prefer native USB per upstream).
- No capture claims in this phase.
