# A-2026-143 — ESP32-S3 RAM to PSRAM DMA stream

```yaml
id: esp32-s3-psram-dma-stream-2026-12
audit_id: A-2026-143
title: ESP32-S3 RAM to PSRAM DMA stream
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
  Two runs of PERIPHERAL.MEM.STREAM on .88, capability 0.8.0 git
  30cdfa6e08fc, IDF v5.5.5. Synthetic int8 IQ, AHB-GDMA from internal
  RAM straight into PSRAM. No RF and no CAP16. The board was restored
  to esp-iq 0.3.4. A-2026-139 through A-2026-142 were not reused.
```

Whether a checked synthetic int8 IQ stream can be held from internal RAM into PSRAM at the byte quantities 32, 80, and 160 MB/s. The numbers are copy rates. They are not sample rates.

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Scope

- In scope: one board, MAC `68:b6:b3:29:33:9c`, ping-pong AHB-GDMA, block sizes 4, 16, 32, and 64 KiB, a 5 s continuous stream, full-block compare and the lighter transport check.
- Out of scope: CAP16, RF, PLL, BLE, Zigbee, I2S, TCP, a paced producer, and a 128 KiB pair.

## Exit-Kriterien

| # | Kriterium | Status |
|---|-----------|--------|
| 1 | 32 MB/s is PASS only if the 5 s stream delivers that rate with a clean check | met, and the result is FAIL |
| 2 | Burst and the 5 s stream are separate | met |
| 3 | The DMA destination is the PSRAM buffer | met |
| 4 | 18 MB/s is stated as a copy rate, not as 16 MS/s | met |
| 5 | `.88` is back on esp-iq 0.3.4 and `.89` was not opened | met |

## Offene Punkte

- 128 KiB was not run.
- The 4 KiB transport line did not fit in the measurement object. The transport peak includes it.
- No idle-tick CPU percent was sampled.
- This is not a PSRAM maximum and not a CAP16 result.

## Kill-Kriterien

```text
NO JUSTIFIED KILL CRITERION
Begründung: A clean copy below 32 MB/s is a measured rate, not a broken pattern.
A copy rate does not become a CAP16 sample rate.
```
