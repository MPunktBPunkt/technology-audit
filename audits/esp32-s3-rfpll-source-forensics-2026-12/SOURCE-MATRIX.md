# Source matrix

Desk reads on 2026-12-03. No C5/C6 register map is treated as an S3 fact.

| Repository | URL | Commit | Date | License | Role | Relation to ESPARGOS/esp-sdr |
|------------|-----|--------|------|---------|------|------------------------------|
| h0m3us3r/eSpDR | https://github.com/h0m3us3r/eSpDR | `f279bf823eee41796dfd1ac21f13e1ed9b418c82` | 2026-10-02 02:21 UTC | 0BSD | S3 LO planner, SDM writes, VCO scan, 5/6 bit | Upstream of the **idea**. Not a subtree of esp-sdr. |
| ESPARGOS/esp-sdr | https://github.com/ESPARGOS/esp-sdr | `3ab3b65bb62f2d9427ee33c2c3b627427e729294` | 2026-11-16 22:13 +0100 | GPL-3.0-or-later | S3 burst RX used as the pin | Desk clone `audits/esp32-iq-capture-2026-11/desk/esp-sdr` |
| MPunktBPunkt/ESP32.esp-iq | local `projects/esp-iq` | product tree read in place; adapter names pin `3ab3b65` | — | product | CAP16 path actually measured in A-134 | Port of dump + `set_chanfreq` only |
| whstudio123/esp32-iq-tx | https://github.com/whstudio123/esp32-iq-tx | `cf88cb6ab367c9db44d5af81d85923cfc883751e` | 2026-10-15 | GPL-3.0-or-later | S3 TX playback / NCO clears | Separate TX tree. Same `set_chanfreq` symbol, different playback register. |
| lozaning/ESP32SDR | https://github.com/lozaning/ESP32SDR | `dbff7bb8ca8470e92e18de9cfd3f81aabe55f6f1` | 2026-09-30 | not restated here | Older S3 receiver | `set_chanfreq` only. No SDM writer, no 5/6 selector. Predates the eSpDR 5/6 commit. |

Supplemental trees (z2labs/esp-sdr-bridge, djObsidian/wifi-sdr, tinyrange/renvo_emu, Atul-8/esp32c5-rf-gadget) were **not** used. They do not contain an S3 ROM listing for `set_chanfreq`, and a C5/C6 map must not fill that hole.

## Files that actually decide FREQ

| File | Tree @ pin | What it does |
|------|------------|--------------|
| `esp32s3/src/lo_plan.h` | eSpDR `f279bf8` | Integer planner. Computes `W`. Does not touch hardware. |
| `esp32s3/src/radio.c` `tune_pll` | eSpDR `f279bf8` | Writes `0x63` SDM bytes, restarts RFPLL cal, scans 512 VCO codes, then sets CKGEN. |
| `esp32s3/src/board.h` | eSpDR `f279bf8` | Names `I2C_RFPLL 0x62`, `I2C_SDM 0x63`, `I2C_BB_FILTER 0x67`. |
| `main/common/rx_lo.h` | esp-sdr `3ab3b65` | 6/5 MHz plan + CKGEN bit. No `W`. |
| `main/targets/esp32s3/receiver.c` `s3_tune` | esp-sdr `3ab3b65` | ROM `set_chanfreq` / `set_rf_freq_offset`. |
| `main/common/rx_recalibration.c` | esp-sdr `3ab3b65` | S3 measurement retune is again `set_rf_freq_offset`. No capacitor scan. |
| `esp-iq/src/iq/EspSdrCaptureAdapter.cpp` `prepare_rx` | esp-iq | `set_chanfreq(use, 0)` only. |
| `firmware/src/targets/esp32s3.c` `iq_backend_start` | esp32-iq-tx `cf88cb6` | `set_chanfreq(channel grid)` then playback register `0x60033d64` and three NCO-bit clears. |

## Provenance

```
eSpDR f279bf8 (2026-10-02 02:21 UTC)
  full S3 planner + tune_pll + CKGEN 0x65:0[4]
        │
        │  PROVEN for the mechanism
        │  commit 9cfc5e0fbf (2026-10-02 16:38 UTC)
        │  message: "Add 5/6 LO tuning, thanks to h0m3us3r’s eSpDR"
        │  new file rx_lo.h writes the same bit and scales by 1200/1000
        │  NOT a paste of tune_pll(); SDM stays inside the ROM
        ▼
ESPARGOS/esp-sdr  (that commit, still present at 3ab3b65)
        │
        │  PROVEN for the dump engine and set_chanfreq
        │  NOT TAKEN for rx_lo.h, set_rf_freq_offset, FOFS, BANDWIDTH
        ▼
esp-iq EspSdrCaptureAdapter.cpp
```

Ring capture is a second, separate attribution. `ring_capture.c` says the bank scheme follows eSpDR `capture.c`. That file exists and does the same sentinel / bank-switch loop on four banks and two cores. The esp-sdr port is one core and three banks. Provenance of the **idea**: PROVEN by the in-tree comment plus the matching source. It is an adaptation, not a copy.

`ESP32SDR` @ `dbff7bb` (2026-09-30) still calls `set_chanfreq` without `rx_lo_select`. It is not the parent of the 5/6 patch.

## What was not copied

| eSpDR behavior | In esp-sdr S3 @ 3ab3b65 | In esp-iq |
|----------------|-------------------------|-----------|
| `esp32s3_plan_lo` / `W` | absent | absent |
| writes to `0x63:0/3/4/5` | absent | absent |
| 512-code VCO scan | absent (present for **S2** in `pll.h`, and for C61/S31 in `rx_pll_cal.h`) | absent |
| CKGEN `0x65:0[4]` | `rx_lo_select` | absent |
| `set_rf_freq_offset` | yes, off-grid and on any `FOFS` | absent |
| `BANDWIDTH` → `0x67:4/5` | yes, only after that command | absent |
