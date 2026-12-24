# A-2026-144 — ESP32-S3 Wi-Fi CSI into PSRAM

```yaml
id: esp32-s3-wifi-csi-psram-2026-12
audit_id: A-2026-144
title: ESP32-S3 Wi-Fi CSI into PSRAM, read-only RF snapshot
project_id: esp32-esp-iq
started: 2026-12-04
ended: 2026-12-04
status: evidence
profile: lab-tool
environment: lab
standard_version: "0.7.2"
product_repo: ESP32.esp-capability
technologies:
  - esp32-s3-silicon
related_audits:
  - esp32-s3-rfpll-basics-vco-2026-12
  - esp32-s3-tune-trace-2026-12
note: >
  CSI holds and a read-only register snapshot on .88, capability 0.9.0
  git 965595c5db48, IDF v5.5.5. No transmit and no register write.
  The board was restored to esp-iq 0.3.4. A-2026-139 through A-2026-143
  were not reused. .89 was not opened.
```

Whether the associated Wi-Fi PHY on `.88` delivers CSI that can be stored in PSRAM without loss, and which previously read register bytes are stable on that station.

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Scope

- In scope: one board, MAC `68:b6:b3:29:33:9c`, public CSI and Wi-Fi getters, `rom_chip_i2c_readReg` for the blocks already read in earlier audits, `regi2c_ctrl_read_reg` for digital BBPLL block `0x66`.
- Out of scope: register writes, PLL tuning, TX, promiscuous mode, CAP16, and any change to `.89`.

## Exit-Kriterien

| # | Kriterium | Status |
|---|-----------|--------|
| 1 | CSI from the associated AP is stored in PSRAM with no gap and no checksum miss | met |
| 2 | Channel and bandwidth changes are recorded from the public getters | met |
| 3 | Register bytes stay raw. A correlation is not a register function | met |
| 4 | No register write and no tune call | met |

## Results

The four timed holds and the register image are in the claims. Off the association, CSI callbacks were 0 and several RF-block reads were `0x00`. Those zeros are not a PLL word. The associated image returned on the next hold.
