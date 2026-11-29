# VALIDATION — Lab plan

```yaml
audit: esp32-iq-capture-2026-11
board: ESP32-S3 .88 (when restored to esp-sdr) + optional 2nd RX
```

## Claim boundaries

| Class | Examples |
|-------|----------|
| FACT (prior) | CAP16 works on `.88` with pin (A-2026-121) |
| MEASURED (this audit) | Only after host tool Lab runs |
| UNKNOWN | absolute dBm; full analog BW; continuous 80 MS/s host |

## RX-01 — No signal / noise

Noise floor, I/Q distribution, FFT baseline. Relative only.

## RX-02 — Known CW

Known RF tone (lab generator / SA-confirmed). Check peak location vs FREQ, stability, qualitative shape.

## RX-03 — Frequency ladder

Several known frequencies → observed FFT peak vs commanded. Document crystal/offset.

## RX-04 — BLE Advertising

Reuse A-2026-122 setup: burst visible; IQCAP saved; AA offline optional (not required for tool PASS).

## Sample-rate matrix

At least **16 MS/s** and **80 MS/s**:

- configured rate vs sample_count  
- theoretical duration `N/Fs` vs `capture_us`  
- USB/UART transfer time (≠ capture time)  
- host decode + FFT time  

## Spectrum Analyzer cross-check

Same signal: S3 IQCAP spectrum vs physical SA — center, relative BW, peak position, sidebands, burst duration. **No amplitude identity claim.**

## Performance log

`t_capture`, `t_transfer`, `t_decode`, `t_fft`, `t_render` per run.

## Hook: A-2026-123

Must support:

```text
S3 TX (.88) → RF → S3 RX → CAP16 → IQCAP → Spectrum/IQ/hash
```

for IQ-01…05 (constant, tone, conjugate, phase invert, short sequence).
