# Continuous capture & on-chip FFT

```yaml
audit: esp32-raw-iq-modem-capture-2026-11
pin: esp-sdr@3ab3b65
```

## Definition (must not be watered down)

**Continuous capture** (ESPARGOS): dump engine keeps recording **without gaps in the RF writer**, while spectra are computed; **only a small share** of samples enter FFT windows. Viewer shows **FFT coverage**. Native USB only for continuous spectra on C6/C61/S3/S31.

**Not:** lossless 80 MS/s I/Q to PC. → `REJECTED` (`EVID-IQ-2026-11-29-REJ-80HOST`).

## Modes matrix (upstream docs — desk FACT)

| Chip | Continuous RF + on-chip FFT | Snapshot FFT |
|------|-----------------------------|--------------|
| Classic / C2 / C3 / C5 / H2 / S2 | — | 256–2048 |
| C6 / C61 | 256 bins @ native USB | larger / UART snapshot |
| **S3** | 256–2048 @ native USB | — (S3 spectra require USB) |
| S31 | 256–2048 @ USB | UART snapshots |

Source: `docs/spectrum.md`.

## Ring pipeline (desk)

```text
Dump engine circular (16 384-sample ring concept)
  → bank N filling (engine owns)
  → bank N-1 handed to CPU (FFT / FIR / IQS)
  → bank returned before wrap
```

Code: `main/common/ring_capture.c` (+ S3 worker core). Overrun → marker / gap flags (`FACT` docs).

## On-chip FFT vs Sheet `sdr-spectrum-fft`

| | ESP-SDR SPEC | `sdr-spectrum-fft` |
|--|--------------|-------------------|
| Where | On ESP32 | Typically host (RTL/PiDrive) |
| Input | Dump-engine I/Q | RTL-SDR IQ |
| Output | `SPC1` frames | JSON/CLI curves |
| Relation | **Do not merge sheets** | Pattern H only |

## S3 IQS (continuous baseband to host)

| Stage | Detail | Status |
|-------|--------|--------|
| Ring rate | typically 16 MS/s (`rate_code` 0/1/6) | `FACT` docs |
| Decimation | 64…1024 (pow2) | `FACT` |
| Output rate | 250 … 15.625 kS/s | `FACT` math/docs |
| Bits | 4 / 8 / 16 | `FACT` |
| Processing | core1 FIR stages | `FACT` docs |
| Transport | native USB only | `FACT` |

Full 80 MS/s continuous to host without external HW (eSpDR FPGA path) remains **out of first PoC** and is a separate category (eSpDR).
