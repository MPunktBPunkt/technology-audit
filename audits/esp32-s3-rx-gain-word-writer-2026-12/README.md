# A-2026-156 — software stores of 0x6001c02c

```yaml
id: esp32-s3-rx-gain-word-writer-2026-12
audit_id: A-2026-156
title: ROM and the linked image store 0x6001c02c from five functions, and only the PHY backup restore can rewrite a saved full word
project_id: esp32-esp-iq
started: 2026-12-05
ended: 2026-12-05
status: evidence
profile: lab-tool
environment: desk
standard_version: "0.7.2"
product_repo: ESP32.esp-capability
technologies:
  - esp32-s3-silicon
related_audits:
  - esp32-s3-rx-gain-force-bit-2026-12
  - esp32-s3-rx-gain-force-2026-12
note: >
  Desk only. No board was opened. The 0.17.1 image and the ESP32-S3 ROM
  were disassembled. A-2026-139 through A-2026-155 were not edited.
  Gate 15B and Gate 15C were not started.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Question

Which code writes `0x6001c02c` again within about 40–60 ms after `phy_force_rx_gain(1, 0)` has set bit 23?

## Evidence

ESP32.esp-capability `docs/evidence/2026-12-05-rx-gain-word-writers/REPORT.md`.

The measured words `0x364052ed`, `0x004052ed`, and `0x00c052ed` are A-2026-155. They were not measured again.

## FACT

- `rom_rx_gain_force` writes bits 31:24 from argument 1 and bit 23 from bit 0 of argument 0. Bits 22:0 stay. Argument 0 bits 1..7 do not reach the register.
- `phy_force_rx_gain` is that call after an 8-bit mask. In the linked image its callers are the RGAIN command and its restore. `labCap1` calls the ROM function directly. None of those is a timer.
- `rom_phy_dig_reg_backup` with argument 0 writes buffer offset 48 back as a full word. `esp_phy_disable` saves. `esp_phy_enable` restores after a save has been taken. The Wi-Fi OSI table holds the wrappers.
- `rom_enable_agc`, `rom_agc_reg_init`, `rom_pbus_force_mode`, and `phy_force_rx_gain_trig` also store the address. Their end states are high byte `0x3e`, `0x32`, `0x32`, and `0x46`, with bit 23 clear.
- `set_rx_gain_table` replaces bits 14:8 only. The AGC enable and disable functions do not store this address.
- `phy_get_rx_gain` does not read this address. Its return is the low 8 bits of an unnamed call. 82 is not shown to be `0x36`.

## INFERENCE

The PHY backup restore is the only linked software store that can put a previously saved `0x364052ed` or `0x004052ed` back without a call from this firmware. The station image leaves Arduino's default `WIFI_PS_MIN_MODEM` in place on the RGAIN path. The header says that mode wakes for a beacon every DTIM period. That names the software class. It does not prove the hook ran in the measured window.

## UNKNOWN

Whether the hook ran during those 20–60 ms. Whether the baseband writes the register with no CPU store. Whether bits 31:24 are a gain index. Whether bit 23 is a force or manual enable, beyond the fact that the ROM function writes it. Whether a held bit-23 value of 1 is possible.

## REJECTED

- `rom_enable_agc`, `rom_agc_reg_init`, `rom_pbus_force_mode`, and `phy_force_rx_gain_trig` as the writer of the measured spontaneous words. Their end states are not `0x36` or `0x00`.
- A DMA descriptor in this image. The address is not present as a descriptor literal.
- The community names "gain index" and "force/manual" as proven functions of the two fields.
- Gate 15B and Gate 15C as the next step. A forced bit that does not stay makes a gain A/B capture uncontrolled.

## Next gate

Fall B. No AGC measurement and no CAP16. The smallest later hardware check, not run, is `WIFI_PS_NONE`, then one serial `phy_force_rx_gain(1, 0)`, then reads of this word only for 200 ms.

## Exit-Kriterien

| # | Kriterium | Status |
|---|-----------|--------|
| 1 | A store of the register is not reported as a physical RX gain | met |
| 2 | The 40 ms writer is not reported as identified unless the call was shown | met |
