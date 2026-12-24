# A-2026-142 — ESP32-S3 synthetic IQ memory and DMA

```yaml
id: esp32-s3-memory-dma-synthetic-iq-2026-12
audit_id: A-2026-142
title: ESP32-S3 synthetic IQ memory and DMA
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
note: >
  Two runs each of PERIPHERAL.MEM.BURST, PERIPHERAL.MEM.HOLD, and
  PERIPHERAL.MEM.DMA on .88, capability 0.7.0 git 78555a291280, IDF v5.5.5.
  Synthetic int8 IQ. No RF and no CAP16. The board was restored to esp-iq 0.3.4.
  A-2026-139, A-2026-140, and A-2026-141 were not reused.
```

How fast the ESP32-S3 moved a checked synthetic int8 IQ buffer through RAM, PSRAM, and AHB-GDMA. The numbers are byte rates of those copies. They are not sample rates.

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Scope

- In scope: one board, MAC `68:b6:b3:29:33:9c`, `memcpy` and `esp_async_memcpy_install_gdma_ahb`, the block sizes those commands actually copied, integrity of the sequence and the IQ pattern.
- Out of scope: CAP16, RF, PLL, BLE, Zigbee, further I2S, TCP, a paced producer queue, and any buffer the allocator skipped.

## Exit-Kriterien

| # | Kriterium | Status |
|---|-----------|--------|
| 1 | Each copied step has a byte count, a duration, and a mismatch count | met |
| 2 | Burst and a multi-second hold are separate results | met |
| 3 | A PSRAM DMA step names the buffers that were copied, without a hidden bounce | met |
| 4 | 374 MB/s is stated as a memcpy byte rate, not as 80 MS/s | met |
| 5 | `.88` is back on esp-iq 0.3.4 and `.89` was not opened | met |

## Offene Punkte

- TCP was not opened.
- No idle-tick CPU percent was sampled. The runner core was 1, and the DMA wait polled.
- 256 KiB was not allocated when a buffer had to sit in internal RAM.
- The 16 KiB memcpy rate is not the 64 KiB PSRAM rate.

## Kill-Kriterien

```text
NO JUSTIFIED KILL CRITERION
Begründung: A checked copy at one block size does not erase a slower checked copy at another size.
A byte rate does not become a CAP16 sample rate.
```
