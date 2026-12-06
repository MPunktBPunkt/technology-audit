# Evidence

| ID | Record | Status |
|----|--------|--------|
| EVID-175-TREE | Desk read of the three checkouts on 2026-12-06 | No new capture and no flash |

Trees read:

- `ESP32.esp-iq` `ce7c225d1596c4711712c00e62a4bfc000ade3d4`, `FW_VERSION` 0.3.9, working tree clean, one commit ahead of `origin/main` at the time of this reading. Vendored esp-hub-base 1.12.0.
- `technology-audit` `6bce9fe481ea81e42e09cf049f42b0c167c98d77`, through A-2026-174, working tree clean, one commit ahead of `origin/main` at the time of this reading.
- `ESP32.esp-capability` `ae7d2cb7eaa99bf44439fa08b2be7b6293dde441`, `FW_VERSION` 0.17.4, clean and level with `origin/main`.

Product paths read: `esp-iq/src/iq/IqSerialLab.cpp`, `esp-iq/src/iq/IqModule.cpp`, `esp-iq/src/iq/IqRemoteTcp.h`, `esp-iq/ProjectConfig.h`. A search of `esp-iq/src` finds no `iq_tx`, `TXTONE`, `TXLOAD`, or NCO playback call, and no lab MAC.

Lab paths read, not copied: `esp-iq/lab/nco_iq_tx_idf/main/nco_iq_tx_main.c` and its CMake `EXTRA_COMPONENT_DIRS` entry, plus `audits/esp32-s3-tx-phy-2026-11/desk/esp32-iq-tx/firmware/include/iq_tx.h` and `src/targets/esp32s3.c`. The S3 caps in that target are 40 and 80 MS/s, 16128 words, alignment 256. `iq_tx_start` on that target calls `set_chanfreq` with the Wi-Fi grid unless `rf_mhz_override` is set, then the factory tone preparation, then optionally clears NCO bit 18.

Claim files read for A-2026-123, A-2026-128, and A-2026-165 through A-2026-172. Those measurements stay in their own evidence. This record does not repeat the spectra and does not move the boards. A-2026-174 already records both boards on the 0.3.9 RX image. That image is not the `nco_iq_tx` image those TX runs flashed.
