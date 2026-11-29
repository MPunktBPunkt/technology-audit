# Evidence — A-2026-122

## Inherited from A-2026-121 (do not re-hypothesis)

| ID | Claim / fact | Source |
|----|--------------|--------|
| EVID-IQ-CAP16-S3-88 | CAP16 3/3 CRC-ok on ESP32-S3 .88; raw int8 `(I,-Q)` | A-2026-121 lab `2026-11-29-s3-88/` |
| EVID-IQ-SPEC-S3-88 | SPEC 2/2 CRC-ok; 256 bins @ 80 MS/s; 2442 / 2412 MHz | A-2026-121 |
| EVID-IQ-USB-ACM1 | Native USB `/dev/ttyACM1` via CT100 `dev6` | A-2026-121 host-usb |
| C-IQ-008 | FACT — CAP16 Raw I/Q on real S3 | A-2026-121 claims |
| C-IQ-011 | FACT — SPEC spectrum path | A-2026-121 claims |

## Desk forensics (this audit)

| ID | Observation | Epistemic | Artefact |
|----|-------------|-----------|----------|
| EVID-PHY-LIBBTBB-LE | `libbtbb` exposes LE packet structs / symbols API (`bluetooth_le_packet.h`); input is **demodulated symbols**, not complex IQ | FACT (code) | `work/upstream/libbtbb/` |
| EVID-PHY-GRBT-LE | `gr-bluetooth` has LE path: `SYMBOL_RATE=1e6`, `SYMBOLS_PER_LOW_ENERGY_PREAMBLE_AA=40`, `gr_complex` input; repo **archived** | FACT (code+repo) | `work/upstream/gr-bluetooth/` |
| EVID-PHY-SOAPY-S31 | `SoapyESPSDR` targets continuous S31 streaming, not S3 CAP16 dump | FACT (code) | `work/upstream/SoapyESPSDR/` |
| EVID-PHY-BRIDGE-IQS | `esp-sdr-bridge` / IQS path: S3 @ 16 MS/s DDC → host ≤**250 kS/s** SpyServer/rtl_tcp | FACT (README) | `work/upstream/esp-sdr-bridge/` |
| EVID-PHY-CAP-WINDOW | CAP16 n=4096 @ 80 MS/s ⇒ **51.2 µs**; max n=16380 @ 16 MS/s ⇒ **1023.75 µs**; BLE ADV ~176–376 µs | MEASURED/INFERENCE | math from A-2026-121 sizes + BLE timing |
| EVID-PHY-IQS-VS-BLE | 250 kS/s < 1 Msps BLE 1M symbol rate → continuous IQS **insufficient** for BLE 1M Nyquist/symbol recovery as shipped | INFERENCE | rates comparison |

## Phase 5 synthetic (2026-11-29)

| ID | Observation | Epistemic | Artefact |
|----|-------------|-----------|----------|
| EVID-PHY-SYNTH-VECTOR | ADV_IND ground truth; AA `0x8E89BED6`; CRC `38fb8b`; Scapy CRC cross-check OK | FACT | `lab/2026-11-29-synthetic/vectors/A_ideal/` |
| EVID-PHY-SYNTH-PARAMS | GFSK BT=0.5, Δf=±250 kHz, 1 Msym/s; cited R&S / BT primer / TI | FACT | `lab/.../params.json` |
| EVID-PHY-SYNTH-SIG | Signal validation (mag/phase/freq/spectrum/duration) before PHY | FACT | `results/*/signal_validate.json` |
| EVID-PHY-SYNTH-NORM | CAP16-like `(I,-Q)` int8 @ 80 MS/s ↔ normalizer cf32 | FACT | `tools/normalizer.py`, `normalized_*.json` |
| EVID-PHY-GRBT-BLOCKED | gr-bluetooth not runnable: no GNU Radio; archived GR3.7 — blockade **H** | FACT | `results/PHASE5-SUMMARY.json` |
| EVID-PHY-SYNTH-DECODE | Ideal path: CRC-valid payload match after normalizer + Fallback D | FACT | `results/A_ideal/result.json` |
| EVID-PHY-SYNTH-MATRIX | A–D PASS; E wrong IQ / wrong rate FAIL (AA not found) | FACT | `results/PHASE5-SUMMARY.json` |
| EVID-PHY-LIBBTBB-BUILD | libbtbb not built (cmake missing); role remains post-demod | FACT | host env |

## Pending (Phase 6+)

| ID | Planned |
|----|---------|
| EVID-PHY-REAL-* | Controlled BLE sender + S3 capture |
| EVID-PHY-CORR-* | HCI / bt-analyzer correlation |
| EVID-PHY-NEG-RF-* | Empty channel / wrong CF on real RF |
