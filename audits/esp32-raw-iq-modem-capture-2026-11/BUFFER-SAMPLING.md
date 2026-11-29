# Buffer / sampling audit (desk + math)

```yaml
audit: esp32-raw-iq-modem-capture-2026-11
pin: esp-sdr@3ab3b65
```

## Where samples land (S3 snapshot)

| Item | Value | Status |
|------|-------|--------|
| Aperture | `0x3fcd0000` | `FACT` code |
| Max words | `16380` (`IQ_WORDS`) | `FACT` |
| Bytes | 16380 × 4 = **65520** (~64 KiB − 16 B) | `FACT` math |
| Reservation | linker / owner handoff; heap must not use bank | `FACT` pattern (C3 docs; S3 analogous) |
| Pre-fill marker | `0xa5a0055a` | `FACT` |
| Truncation detect | residual marker → `ERR capture_timeout` | `FACT` code |
| DMA (snapshot) | none | `FACT` (CPU program + HW dump write) |

## Max samples by chip (code `#define`)

| Chip | `IQ_WORDS` / max | Status |
|------|------------------|--------|
| S3, C3, C5, C6, C61, H2, S31 burst | 16380 | `FACT` |
| S2 | 12284 | `FACT` |
| C2 | 8190 | `FACT` |

## Capture duration (math from `IQ_WORDS`)

| Rate | Duration for 16380 samples | Status |
|------|----------------------------|--------|
| 80 MS/s | ≈ **204.75 µs** | `FACT` math (matches docs ~205 µs) |
| 40 MS/s | ≈ 409.5 µs | `FACT` math |
| 16 MS/s | ≈ 1023.75 µs | `FACT` math |

Transfer time after capture = host/USB/UART dependent → Lab `UNKNOWN` until measured.

## S3 rates (advertised in firmware)

From `burst_limits.h` for S3: `80000000,40000000,16000000` → `FACT` (code).

**Actually achievable on our boards** → Lab `UNKNOWN`.

## Data-rate ceilings (illustrative math)

| Scenario | Calc | Implication |
|----------|------|-------------|
| Raw 80 MS/s × 20 bit I/Q | 1.6 Gbit/s | Cannot sustain on USB-Serial/JTAG — aligns with snapshot/decimate design (`FACT` engineering bound) |
| IQS 250 kS/s × 8+8 bit | 4 Mbit/s | In USB CDC ballpark; docs claim gapless 60 s for 4/8-bit (`FACT` upstream measured — our Lab pending) |
| IQS 250 kS/s × 16+16 | ~8 Mbit/s | Docs: ~80 % arrive — `FACT` upstream; verify Lab |

## Overflow / continuity

| Mechanism | Behavior | Status |
|-----------|----------|--------|
| Snapshot incomplete | marker remains | `FACT` |
| Ring overrun | second marker `0xa5c33c5a`; gaps reported | `FACT` docs |
| SPEC bank deadline | stop rather than silent corrupt timing | `FACT` spectrum.md |
