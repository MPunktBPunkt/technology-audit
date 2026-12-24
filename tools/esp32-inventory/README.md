# esp32-inventory

Read-only inventory of an ESP32-family board and of firmware artifacts.

The tool does not call `write-flash`, `erase-flash`, `erase-region`, `write-mem`, or `espefuse`. It does not read NVS or NVS-key partitions, because those can hold credentials. A serial session still resets the chip into the ROM download mode and hard-resets it afterwards so the application can boot again.

```bash
tools/esp32-inventory/esp32-inventory \
  --device lab-s3 \
  --port /dev/ttyACM0 \
  --ip 192.168.178.88 \
  --firmware /path/to/app.bin \
  --bootloader /path/to/bootloader.elf \
  --partition-table /path/to/partitions.csv \
  --sdkconfig /path/to/sdkconfig \
  --dependencies-lock /path/to/dependencies.lock \
  --output inventory.json \
  --evidence-dir evidence/ \
  --verbose
```

HTTP GETs run before any serial reset. `--no-flash-read` stops after chip identity, MAC, flash id, and security info.

Output is JSON. Each section carries `status` and `evidence`. Missing data stays `UNKNOWN`. Versions are not inferred from filenames.
