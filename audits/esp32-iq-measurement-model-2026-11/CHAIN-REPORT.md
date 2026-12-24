# ESP-IQ Capability Chain Final Report (A-127…131)

Date: 2026-11-30

## Chain status

| Audit | Status | EXECUTED | Report | Commit (branch tip) |
|-------|--------|----------|--------|---------------------|
| A-2026-127 RX | PARTIAL | YES | `esp32-rx-capability-2026-11/REPORT.md` | `aaae677` / merge `4704c02` |
| A-2026-128 TX | PARTIAL | YES | `esp32-tx-capability-2026-11/REPORT.md` | `c1b0476` / merge `40f7b8a` |
| A-2026-129 Zigbee | PARTIAL | YES | `esp32-zigbee-iq-feasibility-2026-11/REPORT.md` | `1b2b919` / merge `7ba7eb6` |
| A-2026-130 Ambient BLE | PARTIAL | YES | `esp32-ambient-ble-gap-2026-11/REPORT.md` | `d69fc17` / merge `aa2189d` |
| A-2026-131 Measurement Model | PASS | YES | `esp32-iq-measurement-model-2026-11/REPORT.md` | `13c7e41` / merge `10ee649` |

## PROVEN

- CAP16 burst RX @ 80/40/16 MS/s; relative BB spectrum
- Trusted analysis span **±5 MHz**
- TX: programmable narrowband IQ burst (CW/tone, ±Δf, amp/phase, re-HOLD)
- Controlled GFSK BLE 1M CRC E2E
- Saturation gate RMS≥170
- Continuous 80 MS/s stream **rejected**
- Absolute Hz/dBm **unknown**

## EXPERIMENTAL

- Ambient BLE CRC
- Arbitrary IQ TX fidelity beyond tones/GFSK
- SoftARM pretrigger loops
- 2-FSK / multi-tone RF characterization

## UNKNOWN

- Calibrated LO Hz / dBm
- Effective `.88` LPF −3 dB under AUTO
- Zigbee RF PHY + interop
- Ambient BLE full decode

## REJECTED

- Nyquist = trusted span
- Code load = RF emission
- TX can ⇒ Zigbee can
- Ambient BLE = controlled BLE
- Continuous SDR TX/RX host stream as current capability

## Architecture impact

Phase-14 Analyzer: burst-native, trusted ±5 MHz overlay, saturation flags, controlled BLE tools only; Zigbee/ambient CRC/abs cal/continuous stream not capabilities.

## Next step

Implement Analyzer UI + metadata contracts against A-131 model; optional lab: LPF MEASURED + ambient gain/pretrigger improvements.
