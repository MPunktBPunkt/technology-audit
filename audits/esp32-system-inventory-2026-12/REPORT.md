# A-2026-137 — ESP32 system / firmware inventory

Read-only lab pass on 2026-12-04. Tool: `tools/esp32-inventory` 0.1.0, esptool v5.6.0. Record: [inventory.json](inventory.json). This file does not replace A-2026-135 or A-2026-136.

Serial reads reset the chip into the ROM download loader and hard-reset it afterwards. Flash was not erased or written. eFuses were not programmed. NVS and NVS-key partitions were not read.

The first parser missed `Chip type:` and used zlib's default CRC init. Those two fields in `inventory.json` were corrected from the saved esptool text. The tool source now uses the same checks.

## Executive summary

DEVICE:
Four ESP endpoints, three of them opened on a UART.

- **S3-A** `/dev/ttyACM0`, CH343 `1a86:55d3` serial `54CE026242`, MAC `68:b6:b3:29:33:9c`, HTTP `192.168.178.88`, name `Esp-iq`, firmware **0.3.4**.
- **S3-B** `/dev/ttyACM1`, CH343 `1a86:55d3` serial `54CE025095`, MAC `68:b6:b3:2b:c5:68`, HTTP `192.168.178.89`, name `HuProbe`, firmware **0.3.6**.
- **ESP32-A** `/dev/ttyUSB0`, CP2104 `10c4:ea60` serial `0258691B`, MAC `c8:c9:a3:cb:7b:08`. No IP observed. Application sketch name UNKNOWN.
- **ESP32-B** HTTP only `192.168.178.87`, name `bt-analyzer` **0.4.8**, MAC `c8:c9:a3:cb:37:94`. Serial port not identified. Flash not read.

`/dev/ttyACM2` had no sysfs device and was not opened.

HARDWARE:
Both S3 boards are ESP32-S3 QFN56 revision **v0.1**, crystal 40 MHz, 2 cores, feature string includes 240 MHz and embedded PSRAM 2 MB (AP_3v3), flash JEDEC manufacturer `20` device `4017`, 8 MB, eFuse flash type quad. HTTP `chipRev` 1 is that same v0.1 (`esp_chip_info.h` MXX encoding), not v1.0. ESP32-A is ESP32-D0WDQ6 revision v1.0, crystal 40 MHz, flash manufacturer `5e` device `4016`, 4 MB.

FIRMWARE:
S3-A app0 validation hash equals `ESP32.esp-iq` `iq.0.3.4.esp32s3.bin`. S3-B app0 equals `iq.0.3.6.esp32s3.bin`. Both descriptors say project `arduino-lib-builder`, app version `ee57070`, compile time Jul 20 2026 10:51:03, ESP-IDF **v5.5.5**. That descriptor is the prebuilt core, not `FW_VERSION`. The sketch strings `0.3.4` and `0.3.6` are in the respective files. Source tree `ProjectConfig.h` is already `0.3.6`, so S3-A is one build behind the tree.

ESP-IDF:
v5.5.5 in the running app descriptors, in the bootloaders, and in Arduino core 3.3.11 `esp_idf_version.h`. A separate lab sdkconfig at `esp-iq/lab/nco_iq_tx_idf` is not one of these flashed images. The `.deps/esp-idf` checkout describes as v5.3.2; that pin is not evidence for the boards above.

FreeRTOS:
Header in the same core: `tskKERNEL_VERSION_NUMBER` **V10.5.1**, comment "ESP-IDF SMP modified". Kernel git commit UNKNOWN. Tick rate 1000 Hz is in `qio_qspi/include/sdkconfig.h` (SOURCE), not a runtime readout.

COMPONENTS:
165 prebuilt `.a` archives in the S3 core `lib/` plus six memory-variant archives under `qio_qspi/`. No `dependencies.lock` in ESP32.esp-iq. No link map, so "linked" is UNKNOWN except where a running network stack shows that some Wi-Fi stack is in the image.

WiFi:
S3-A was associated (RSSI -41, IP .88) before the reset. S3-B and ESP32-B answered HTTP, so a Wi-Fi stack was running. Wi-Fi firmware blob version UNKNOWN.

BLE:
Chip features include BT 5 (LE) on both S3s and BT on the D0WDQ6. `CONFIG_BT_NIMBLE_ENABLED` is set in the prebuilt sdkconfig. No BLE host/controller version was read. Controller version and host version UNKNOWN.

USB:
No `303a:1001` function was enumerated at session start. Both S3 UARTs used external CH343 bridges. ESP32-A used a CP2104. USB-Serial/JTAG was not on the bus during this pass. A 2026-11-29 note that S3-A also exposed `303a:1001` stays a prior measurement, not today's enumeration.

PHY:
`libesp_phy.a` is present as a prebuilt archive. None of the three flashed partition tables has a `phy` data partition. PHY init bytes were not read (they may sit in NVS, which was not read). PHY version UNKNOWN.

RF:
No RF register was read or written. A-2026-135 still stands: product `FREQ` on the esp-iq path is ROM `set_chanfreq`, and direct PLL control is not established.

PLL/VCO:
Not retested. Digital PLL block `0x66` and the 2.4 GHz clock generator stay separate, per A-2026-136. VCO hertz, PFD, and a lock bit stay UNKNOWN.

SECURITY:
Both S3s: secure boot disabled, flash encryption disabled, security flags 0. JTAG-disabled and USB-disabled lines were absent from `get-security-info`. ESP32-A: `get-security-info` is not implemented; secure boot and flash encryption UNKNOWN. No keys were dumped.

UNKNOWN:
Task list, runtime CPU Hz, APB Hz, temperature, voltage, mDNS name, Ethernet MAC, FreeRTOS kernel git, per-component revisions, Wi-Fi/PHY blob versions, BLE controller vs host versions, NVS contents, RF calibration bytes, direct RF-PLL access. ESP32-A sketch name and IP. ESP32-B flash image.

NEXT INVESTIGATION:
A runtime diagnostic that prints `esp_clk_cpu_freq`, the PHY version symbol if one exists, and `uxTaskGetSystemState` without changing capture behavior. A link map or ELF for `iq.0.3.6` retained next to the bin. Do not treat that as RF-PLL access.

## Devices

| Property | S3-A .88 | S3-B .89 | ESP32-A UART | ESP32-B HTTP |
|---|---|---|---|---|
| Port | `/dev/ttyACM0` | `/dev/ttyACM1` | `/dev/ttyUSB0` | UNKNOWN |
| USB | `1a86:55d3` CH343 `54CE026242` | `1a86:55d3` CH343 `54CE025095` | `10c4:ea60` CP2104 `0258691B` | UNKNOWN |
| SoC | ESP32-S3 QFN56 | ESP32-S3 QFN56 | ESP32-D0WDQ6 | ESP32-D0WDQ6 (HTTP string) |
| Revision | v0.1 (HTTP chipRev 1) | v0.1 (HTTP chipRev 1) | v1.0 | HTTP chipRev 100 (v1.0 encoding) |
| Cores | 2 | 2 | 2 (feature string) | 2 |
| Crystal | 40 MHz | 40 MHz | 40 MHz | UNKNOWN |
| Feature 240 MHz | in esptool feature string | in esptool feature string | in esptool feature string | UNKNOWN |
| Runtime CPU Hz | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN |
| Flash | 8 MB, mfr `20` dev `4017`, quad eFuse | same | 4 MB, mfr `5e` dev `4016` | HTTP 4096 KB, vendor string Zbit; JEDEC UNKNOWN |
| PSRAM | 2 MB quad AP_3v3, active | same | not in feature string | HTTP 0 |
| Base/Wi-Fi MAC read | `68:b6:b3:29:33:9c` (esptool printed one MAC; HTTP `WiFi.macAddress` matches) | `68:b6:b3:2b:c5:68` | `c8:c9:a3:cb:7b:08` | `c8:c9:a3:cb:37:94` |
| Separate BT MAC | UNKNOWN (esptool 5 `read-mac` printed one MAC) | UNKNOWN | UNKNOWN | UNKNOWN |
| Ethernet MAC | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN |
| Numeric chip id | none (S3 has no chip ID) | none | not printed | UNKNOWN |
| IP | 192.168.178.88 | 192.168.178.89 | UNKNOWN | 192.168.178.87 |
| Hostname / mDNS | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN |
| Name | Esp-iq | HuProbe | UNKNOWN | bt-analyzer |
| Firmware string | 0.3.4 | 0.3.6 | UNKNOWN | 0.4.8 |
| Uptime at sample | 12h 55min, before reset | 4 min, after this tool's reset | UNKNOWN | 159h 2min |
| Reset string | power_on (pre-reset, 12 h up) | power_on (after tool hard-reset) | UNKNOWN | software |
| Temperature / voltage | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN |
| Secure boot | Disabled | Disabled | UNKNOWN | UNKNOWN |
| Flash encryption | Disabled | Disabled | UNKNOWN | UNKNOWN |

S3-A and S3-B are the same module class and the same partition table, with different MACs and different application images. ESP32-A and ESP32-B are both D0WDQ6-class parts and are not the same MAC.

`/api/wifi/extra` on S3-A returned `password: null` and `password_never_exported`. No credential was stored.

## Flash and partitions

S3-A and S3-B, partition-table MD5 `b43513b122c41873a9010b82ec3a25bd`. This matches the Arduino `min_spiffs.csv` layout (nvs, otadata, app0, app1, spiffs, coredump). There is no phy partition.

| Name | Type | Offset | Size |
|---|---|---|---|
| nvs | data/nvs | 0x9000 | 0x5000 |
| otadata | data/ota | 0xe000 | 0x2000 |
| app0 | app/ota_0 | 0x10000 | 0x1E0000 |
| app1 | app/ota_1 | 0x1F0000 | 0x1E0000 |
| spiffs | data/spiffs | 0x3D0000 | 0x20000 |
| coredump | data/coredump | 0x3F0000 | 0x10000 |

NVS contents: NOT_READ. app1 on S3-A starts with `0xFF` (no image). app1 on S3-B starts with `0x36`, which is not ESP image magic `0xE9`; the rest of that partition was not read. otadata slot 0 is `ota_seq` 1, state `0xFFFFFFFF` (`ESP_OTA_IMG_UNDEFINED`), CRC matches `zlib.crc32` of the sequence with init `0xFFFFFFFF`. Slot 1 is erased. The IDF rule `(seq - 1) % 2` selects app0. That agrees with an image only in app0. SPIFFS and coredump bodies were not read.

ESP32-A table MD5 `972dae2ff872a0142d60bad124c0666b`:

| Name | Type | Offset | Size |
|---|---|---|---|
| nvs | data/nvs | 0x9000 | 0x5000 |
| otadata | data/ota | 0xe000 | 0x2000 |
| app0 | app/ota_0 | 0x10000 | 0x140000 |
| app1 | app/ota_1 | 0x150000 | 0x140000 |
| spiffs | data/spiffs | 0x290000 | 0x160000 |
| coredump | data/coredump | 0x3F0000 | 0x10000 |

Same otadata pattern (seq 1 in slot 0). No phy partition. app1 first byte `0x36`, not an image header.

App image headers (S3-A, S3-B, and the ESP32-A app that was read): flash mode DIO, flash freq 80 m. S3 images say flash size 8 MB. ESP32-A app says 4 MB. Segment count 6. Secure version 0. Entry points and ELF SHA256 are in the image-info files under `evidence/`.

The SHA-256 stored as `image_sha256` on a device app is the hash of the padded partition read. esptool reported image size equal to that read. Identity is the validation hash:

| Image | Validation hash | ELF SHA256 field |
|---|---|---|
| S3-A app0 and `iq.0.3.4.esp32s3.bin` | `66a8da412522ddf170fb812cb6882b7925b1b568cfa199736c56f7450b6b627e` | `a7c2502cbcaae1c07c57640881448caf3a3794bafefe64f703340dac1834a764` |
| S3-B app0 and `iq.0.3.6.esp32s3.bin` | `6b8542effe6af306225e98b8f8c3af861a962e0b771b77efa4f4e6750ac6344f` | `72e7534a1f0a0fe2090e06ad44a24c3310c6337868aeb374ee97868c226cc2b1` |
| file `iq.0.3.4` | size 1286064, file SHA-256 `d263855a2a7bd4057eb3d6650740dc8eeeff99623f818be3f65331d772221a5a` | |
| file `iq.0.3.6` | size 1286992, file SHA-256 `970421a8b6dbdf88e6572e0733d6c684b9c16fd73ca449ffcf5cd1288d828cfe` | |

S3-A HTTP `sketchUsed` before the reset was 1286064, equal to the 0.3.4 file size.

## Bootloaders

| Board | Where | Header | ESP-IDF | Compile time | Bootloader version field | Validation hash |
|---|---|---|---|---|---|---|
| S3-A and S3-B (same hash) | offset 0, 32 KB slot | DIO, 80m, 8MB | v5.5.5 | Jul 20 2026 11:15:10 | 1 | `214f7109f730f8ef655043d871c81309f2fa9f88973404a472561cea785494de` |
| Package `esp32s3-libs/.../bootloader_qio_80m.elf` after local `elf2image` | not a device read | QIO, 40m, 1MB | v5.5.5 | Jul 20 2026 11:15:10 | 1 | `a264a591714a037caf81e6d7b1cf8e5c0b74d3cab1b2a2f6cdbeec251661eb72` |
| ESP32-A | offset 0x1000 (offset 0 is `0xFF`) | DIO, 80m, 4MB | v5.5.5 | Jul 20 2026 11:13:25 | 1 | `e2b40af82da5f13d151d387f4e10afa7465df086a7c634c2223636cd74bfc33b` |
| Package `esp32-libs/.../bootloader_qio_80m.elf` after local `elf2image` | not a device read | QIO, 40m, 1MB | v5.5.5 | Jul 20 2026 11:13:25 | 1 | `23dc3d8561458d812873115262f60a967c482f45d24013efdcd1038e0ccaee8d` |

INFERENCE, not a byte-identity claim: the flashed S3 bootloader and the package `bootloader_qio_80m.elf` share entry `0x403c88b8`, the same three segment lengths, checksum `0x59`, and the compile-time string. The validation hashes differ. The flashed header is DIO/80m/8MB and the unpatched ELF image is QIO/40m/1MB. Arduino `boards.txt` sets `build.flash_mode=dio` and `build.boot=qio` for `esp32s3`. The same pattern holds for ESP32-A versus `esp32-libs` `bootloader_qio_80m.elf` (entry `0x400805b4`, checksum `0x83`).

The package bootloader ELF `.comment` is `GCC: (crosstool-NG esp-14.2.0_20260121) 14.2.0`. That string was read from the ELF, not from the running application.

`qio_qspi/include/sdkconfig.h` says `CONFIG_ESPTOOLPY_FLASHSIZE` **16MB** while the S3 app header and the chip both say 8 MB. Those are different fields: the prebuilt sdkconfig versus the image header the FQBN `FlashSize=8M` stamps. The silicon size is the esptool detected 8 MB.

## Toolchain and build

| Item | Value | Status | Evidence |
|---|---|---|---|
| App project name | arduino-lib-builder | FACT | FIRMWARE app descriptor |
| App version field | ee57070 | FACT | same; also inside `libesp_app_format.a` |
| Sketch version | 0.3.4 on S3-A, 0.3.6 on S3-B | FACT | ASCII in the matching bin, plus HTTP |
| ESP-IDF | v5.5.5 | FACT | app descriptor, bootloader, `esp_idf_version.h` |
| IDF git describe | UNKNOWN | UNKNOWN | not in the image |
| Core package | Arduino-ESP32 3.3.11 `package.json` | FACT | SOURCE, the installed tree that contains those strings |
| Compiler of the bootloader ELF | GCC 14.2.0, crosstool-NG esp-14.2.0_20260121 | FACT | ELF `.comment` |
| Compiler of the application | UNKNOWN | UNKNOWN | no `.comment` in the app bin |
| CMake / Ninja / Python of the app build | UNKNOWN | UNKNOWN | no build log stored with the bin |
| Build recipe in the repo | `scripts/build.sh` FQBN `esp32:esp32:esp32s3:PSRAM=enabled,FlashSize=8M,PartitionScheme=min_spiffs` | FACT | SOURCE. Not a stored log that this exact command produced the 0.3.4 file |
| `dependencies.lock` | absent | FACT | path missing |
| `idf_component.yml` of the core | version constraints only | FACT | SOURCE. Not a lock, not proof those versions are linked |
| ELF / map of the sketch | not in the esp-iq tree | FACT | no `.elf` or `.map` found |
| Lab `nco_iq_tx_idf` sdkconfig | ESP32-S3, DIO, 80m, 8MB, CPU config 240, `CONFIG_FREERTOS_HZ` 100 | FACT | SOURCE of that file only. Not matched to a flashed image |

Reproducible build of the exact flashed bytes would need the core commit `ee57070` (the app-version field, not verified here as a git object), the sketch tree that produced that bin, the FQBN, and the toolchain. The bins identify the image. They do not by themselves rebuild it. Dirty state of the machine that compiled them: UNKNOWN.

## FreeRTOS

| Item | Value | Status | Evidence |
|---|---|---|---|
| Version string | V10.5.1 | FACT | `task.h` in core 3.3.11 |
| "ESP-IDF SMP modified" | in the same header comment | FACT | SOURCE |
| Kernel git commit | UNKNOWN | UNKNOWN | header has no commit |
| Tick Hz | 1000 in `qio_qspi` sdkconfig.h | SOURCE only | not read from the running kernel |
| Tickless idle | the key was not in the extracted set | UNKNOWN | |
| SMP | 2 cores reported; SMP config not dumped | INFERENCE that the IDF SMP port is the one in that header, because the image's IDF string matches the package | no map |
| Task watchdog | `CONFIG_ESP_TASK_WDT_EN` 1, timeout 5 s in that sdkconfig | SOURCE | runtime `wdtFire` was 0 on S3-A before reset |
| Heap scheme, queue/semaphore limits | UNKNOWN at runtime | UNKNOWN | |
| Task list | UNKNOWN | UNKNOWN | no `uxTaskGetSystemState` dump |

S3-A HTTP `cpu`, `cpu0`, `cpu1` were 0. In `CpuLoad.cpp` those fields are idle-hook load percents, not a frequency. 0 means the sampler reported no load above its idle baseline, or had not produced a non-zero sample. It is not a CPU clock.

## Components

Present means a prebuilt archive or include directory exists in Arduino-ESP32 3.3.11 `esp32s3-libs`. Version, unless noted, is the package IDF v5.5.5, not a separate component semver. Linked means a link map names the archive. There is no map. "Wi-Fi running" is a runtime fact and does not by itself name the archive.

| Name | In this SDK tree | Version | Linked | Evidence |
|---|---|---|---|---|
| esp_system | `qio_qspi/libesp_system.a` | IDF 5.5.5 package | UNKNOWN | SOURCE |
| freertos | `qio_qspi/libfreertos.a` | header V10.5.1 | UNKNOWN | SOURCE |
| esp_hw_support | `qio_qspi/libesp_hw_support.a` | package | UNKNOWN | SOURCE |
| esp_rom | `libesp_rom.a` | package | UNKNOWN | SOURCE |
| esp_phy | `libesp_phy.a` only; no `phy_init.c` in this tree | UNKNOWN blob version | UNKNOWN | SOURCE |
| esp_wifi | `libesp_wifi.a`, `libnet80211.a` | UNKNOWN blob version | Wi-Fi was up on the HTTP boards; archive link UNKNOWN | RUNTIME + SOURCE |
| esp_coex / coexist | `libesp_coex.a`, `libcoexist.a` | package | UNKNOWN | SOURCE |
| bt / btdm | `libbt.a`, `libbtdm_app.a` | UNKNOWN controller version | UNKNOWN | SOURCE |
| NimBLE | no archive whose name contains nimble; `CONFIG_BT_NIMBLE_ENABLED` is 1 in `qio_qspi` sdkconfig.h | UNKNOWN | UNKNOWN whether the sketch starts it | SOURCE |
| esp_netif, lwip | `libesp_netif.a`, `liblwip.a` | package | INFERENCE for HTTP devices (a TCP stack answered) | RUNTIME + SOURCE |
| mbedtls, esp-tls | `libmbedtls.a`, `libesp-tls.a` | package | UNKNOWN | SOURCE |
| esp_http_client / server | `libesp_http_client.a`, `libesp_http_server.a` | package | HTTP server answered | RUNTIME + SOURCE |
| nvs_flash | `libnvs_flash.a` | package | UNKNOWN | SOURCE |
| spi_flash | `qio_qspi/libspi_flash.a` | package | UNKNOWN | SOURCE |
| app_update, bootloader_support | `libapp_update.a`, variant `libbootloader_support.a` | package | UNKNOWN | SOURCE |
| esp_partition | `libesp_partition.a` | package | UNKNOWN | SOURCE |
| efuse | `libefuse.a` | package | UNKNOWN | SOURCE |
| heap | `libheap.a` | package | UNKNOWN | SOURCE |
| esp_timer, esp_event, esp_pm | matching `libesp_*.a` | package | UNKNOWN | SOURCE |
| log, vfs, console | `liblog.a`, `libvfs.a`, `libconsole.a` | package | UNKNOWN | SOURCE |
| USB Serial/JTAG driver | `libesp_driver_usb_serial_jtag.a` | package | UNKNOWN | SOURCE |
| TinyUSB | `libarduino_tinyusb.a`; sdkconfig `CONFIG_TINYUSB_ENABLED` 1 | package | UNKNOWN; `303a:1001` was not enumerated | SOURCE |
| USB | `libusb.a` | package | UNKNOWN | SOURCE |
| GPIO, UART, SPI, I2C, I2S, RMT, LEDC, GPTimer, MCPWM, SDM, SDMMC | `libesp_driver_*.a` as named in inventory.json | package | UNKNOWN which ones the sketch calls | SOURCE |
| parlio, DAC | no archive name contained those strings | UNKNOWN | may be inside `libdriver.a` or `libhal.a`; not proven | SOURCE |
| SPIFFS, FAT, LittleFS | `libspiffs.a`, `libfatfs.a`, `libjoltwallet__littlefs.a` | LittleFS constraint in yml, resolved revision UNKNOWN | partition subtype spiffs is present; filesystem not mounted by this tool | PARTITION + SOURCE |
| Managed-component include dirs | `espressif__*` and `joltwallet__littlefs` under `include/` | constraints in core `idf_component.yml` only | UNKNOWN | SOURCE |

The full archive list is `inventory.json` → `arduino_sdk.common_libraries`. Declared yml constraints (not resolved pins) include mdns `^1.11.2`, esp_modem `^2.0.2`, esp-zboss-lib `==1.6.4`, esp-zigbee-lib `==1.6.8`, esp-dsp `^1.8.0`, littlefs `^1.22.1`. Those constraints are the Arduino core's manifest. They are not evidence the esp-iq sketch calls them.

## Clocks, Wi-Fi, BLE, USB, peripherals

CPU frequency configured in `qio_qspi` sdkconfig and in `boards.txt` `f_cpu` is 240 MHz. esptool's feature line also contains `240MHz`. Neither is a measurement of the clock the CPU was using. APB, PLL dividers, and DFS were not read. XTAL 40 MHz is the esptool crystal line (FACT) and `CONFIG_XTAL_FREQ` 40 (SOURCE).

Do not read the 240 MHz feature, or digital PLL_CLK at 320/480 MHz from A-2026-136, as the 2.4 GHz radio clock.

Wi-Fi country, channel, PHY mode, and calibration state were not queried. S3-A IQ status before the reset said `cfgFreqMhz` 2442, `cfgRate` 0, `cfgSamples` 4096, `error` `not_ready`, pin `ESPARGOS/esp-sdr@3ab3b65`. That is the firmware's stored IQ configuration, not a live RF measurement from this audit. S3-B's post-reset IQ status had the same pin and `fw` 0.3.6.

BLE 1M/2M/Coded appear as NimBLE Kconfig symbols in the prebuilt sdkconfig (`CONFIG_BT_NIMBLE_LL_CFG_FEAT_LE_2M_PHY`, `CONFIG_BT_NIMBLE_LL_CFG_FEAT_LE_CODED_PHY`). That is SOURCE of the core build. It is not a controller-version readout and not proof the application enabled those PHYs.

`boards.txt` default `esp32s3.build.usb_mode=1` is the menu "Hardware CDC and JTAG". `cdc_on_boot` default is 0. The esp-iq FQBN does not override USBMode. That is the recipe, not a USB descriptor captured today. No USB descriptor, VID `303a`, or endpoint map was read from a device. DMA channels, ADC/I2S sample rates, and IQ DMA buffer sizes were not dumped from the running firmware.

## RF / PHY access boundary

Answers use this inventory plus A-2026-135 and A-2026-136. Nothing here newly demonstrates direct RF control.

1. RF-related software identified: prebuilt `libesp_phy.a`, `libesp_wifi.a`, `libnet80211.a`, `libbt.a`, `libbtdm_app.a`, `libesp_coex.a`, `libcoexist.a`. Chip feature strings name Wi-Fi and Bluetooth.
2. PHY software identified: `libesp_phy.a`. No `phy` partition on the three flashed tables.
3. Open source in this install: not established per archive. The core ships those RF/PHY names as `.a` files. This tree has no `phy_init.c` next to `libesp_phy.a`.
4. Binary-only: the PHY, Wi-Fi controller (`libnet80211.a`), and Bluetooth controller (`libbtdm_app.a`) archives are prebuilt in this package. This audit did not rebuild them from source.
5. ROM: not newly disassembled. A-2026-135: product `FREQ` calls ROM `set_chanfreq`. The ROM body is still UNKNOWN there (`C-S3PLL-004`).
6. ESP-IDF: the app descriptor and bootloaders say v5.5.5, which matches this core.
7. Firmware: the esp-iq sketch strings and the IQ pin live in the application image. They call into the core and ROM; this inventory did not add a new call graph.
8. Public registers: A-2026-136. The datasheet describes a 2.4 GHz clock generator and does not publish PFD, modulus, VCO hertz, capacitor-code width, or a lock-bit address. Digital PLL block `0x66` is not that generator.
9. APIs: public ESP-IDF Wi-Fi and PHY-init APIs exist upstream. A user-facing RF-PLL programming API was not found in this pass.
10. Reachable from the esp-iq sketch, already recorded in A-2026-135: ROM `set_chanfreq` on the product path. `set_rf_freq_offset` is not on the CAP16 path.
11. Reachable only through ESP-IDF: not separated further here. No map.
12. Internal to the PHY/controller binary: UNKNOWN which functions those archives call.
13. UNKNOWN: PHY version, Wi-Fi blob version, BT controller version, BT host version, RF calibration bytes, direct PLL/VCO/NCO control.
14. Could be updated in principle: the application image (OTA slots exist; app1 is empty) and, by reflashing, the bootloader. This audit did not update anything.
15. Hardware-bound: chip revision v0.1, package QFN56, flash JEDEC, base MAC, embedded PSRAM size from the feature string and from the firmware's eFuse decode.
16. ESP-IDF differences actually seen: the running images and bootloaders are v5.5.5. The unused lab sdkconfig does not name an IDF version; `.deps/esp-idf` is v5.3.2. No PHY-binary diff between those IDF versions was taken.
17. Chip revisions seen: S3 v0.1 on both boards, D0WDQ6 v1.0 on ESP32-A. No PHY difference between those revisions was measured here.
18. Different PHY binaries: not observed. Both S3 bootloaders share one validation hash. The two S3 apps differ (0.3.4 vs 0.3.6) but both report ESP-IDF v5.5.5 and the same app-descriptor compile time, which is the core's `libesp_app_format.a` stamp.
19. Different RF calibration data: UNKNOWN. No phy partition, and NVS was not read. Do not infer that the calibration is identical.
20. IQ below the normal ESP-IDF API: prior audits already show a ROM `set_chanfreq` plus a modem-dump path. This inventory confirms the running images still carry the esp-sdr pin string. It does not show a new, directly programmable RF PLL. "Library present" is not "register accessible".

| Block | FACT | Software access | Register access | Public API | Direct control |
|---|---|---|---|---|---|
| Digital / CPU PLL (A-2026-136, block 0x66) | Not the 2.4 GHz LO | not retested | not retested | IDF clock driver exists upstream | UNKNOWN here |
| 2.4 GHz clock generator | Datasheet describes it; no PFD/VCO numbers | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN |
| ROM `set_chanfreq` | Prior FACT on the product path | via that ROM call, on the firmware that calls it | body UNKNOWN | not a documented PLL API | not established |
| `libesp_phy.a` | Present in the SDK | only as a linked blob if the app links it; map UNKNOWN | UNKNOWN | PHY init APIs exist upstream | UNKNOWN |

## What stayed UNKNOWN on purpose

Tasks and stack watermarks, runtime CPU/APB/RTC clocks, temperature, brownout counters beyond the HTTP reset string, Ethernet, mDNS, BLE versions, Wi-Fi country and PHY calibration state, NVS, coredump and SPIFFS bodies, ESP32-A application name and IP, ESP32-B flash hash, kernel git, component git revisions, and any RF-PLL register.

## Conflicts with older notes

None on the two MACs that PHASE1 already recorded (`68:b6:b3:29:33:9c` and `c8:c9:a3:cb:7b:08`). Today's esptool lines match those MACs.

`chipRev` 1 and esptool `v0.1` are the same MXX encoding, not a conflict.

sdkconfig flash size 16 MB vs detected flash 8 MB is a prebuilt-config vs image-header difference, not two measurements of the chip.

`303a:1001` was reported for S3-A on 2026-11-29 and was absent from `lsusb` at the start of this session. Cable and USB mode were not re-checked. Both observations stand.
