# Evidence — A-2026-137

Raw tool output is in [evidence/](evidence/) and [inventory.json](inventory.json). The inventory JSON was corrected after the run on two parser bugs: `Chip type:` was not matched by the first regex, and the OTA CRC used zlib's default init. The tool source now matches the corrected checks. The saved esptool text was not edited.

| ID | What | Status | Where |
|----|------|--------|-------|
| `EVID-INV-POLICY` | No write-flash, erase, or eFuse command. NVS bytes not read. | FACT | `tools/esp32-inventory/esp32_inventory.py` allowlist; inventory `policy` |
| `EVID-INV-HTTP-88` | Pre-reset `GET http://192.168.178.88/api/status` and diag routes | FACT / RUNTIME | `evidence/api_status.json`, inventory `http` |
| `EVID-INV-ACM0` | esptool on `/dev/ttyACM0`, CH343 serial `54CE026242` | FACT | `evidence/dev_ttyACM0-*.txt` |
| `EVID-INV-ACM1` | esptool on `/dev/ttyACM1`, CH343 serial `54CE025095` | FACT | `evidence/dev_ttyACM1-*.txt` |
| `EVID-INV-USB0` | esptool on `/dev/ttyUSB0`, CP2104 serial `0258691B`; bootloader re-read at `0x1000` | FACT | `evidence/dev_ttyUSB0-*.txt` |
| `EVID-INV-HTTP-89` | Post-reset `GET http://192.168.178.89/api/status` | FACT / RUNTIME | `evidence/http-89-_api_status.json` |
| `EVID-INV-HTTP-87` | `GET http://192.168.178.87/api/status`. Serial port not identified. Flash not read. | FACT / RUNTIME | `evidence/http-87-_api_status.json` |
| `EVID-INV-HASH` | App validation hashes vs `ESP32.esp-iq` `iq.0.3.4` and `iq.0.3.6` bins | FACT / FIRMWARE | image-info text in `evidence/` |
| `EVID-INV-PART` | Partition tables and otadata words | FACT / PARTITION | inventory `devices[].partitions` |
| `EVID-INV-SDK` | Arduino-ESP32 3.3.11 prebuilt tree, `esp_idf_version.h` 5.5.5, FreeRTOS header `V10.5.1` | FACT / SOURCE | installed package; inventory `arduino_sdk` |
| `EVID-INV-RF` | This audit did not read or write RF/PHY registers | FACT | tool has no such command; A-2026-135/136 remain the PLL record |

Prior board records that still match today's MAC reads, and are not rewritten here:

- `audits/esp32-raw-iq-modem-capture-2026-11/lab/2026-11-29-s3-88/PHASE1-BOARD.md` — S3 `.88` MAC `68:b6:b3:29:33:9c`, classic MAC `c8:c9:a3:cb:7b:08`.
- A-2026-135 / A-2026-136 — ROM `set_chanfreq` path and the digital-PLL vs 2.4 GHz split. Not retested.
