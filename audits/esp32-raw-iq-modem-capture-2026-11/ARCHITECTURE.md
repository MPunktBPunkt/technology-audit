# Architecture — signal path with evidence tags

```yaml
audit: esp32-raw-iq-modem-capture-2026-11
pin: esp-sdr@3ab3b65
```

```text
Antenna
   │
   ▼
LNA / Mixer / Filter          [INFERENCE — standard RX chain; not re-derived here]
   │
   ▼
ADC / Baseband                [HYPOTHESIS detail — ESPARGOS: "ADC side of receiver"]
   │
   ├──► Wi-Fi / BT modem      [FACT — normal path; ignored after tune]
   │
   └──► Dump engine           [FACT — how-it-works + receiver.c]
           │
           ▼
        SRAM bank(s)          [FACT — fixed aperture; S3 0x3fcd0000 snapshot]
           │
           ▼
        CPU read              [FACT — after owner restore / bank handoff]
           │
           ├── Burst CAP* ──► USB / UART protocol   [FACT]
           ├── SPEC FFT   ──► compact spectra       [FACT]
           └── IQS / ring ──► decimated IQ / ring   [FACT S3 docs+code]
```

## Per-arrow desk status

| Edge | Beleg | Status |
|------|-------|--------|
| ADC → modem (normal) | `docs/how-it-works.md` diagram + prose | `FACT` (project architecture) |
| ADC → dump engine | same; lane I/Q select in code | `FACT` that firmware programs this path; silicon internals `INFERENCE`/`HYPOTHESIS` |
| Dump → SRAM | `REG_WRITE` owner + buffer fill/check | `FACT` (code) |
| SRAM → CPU | marker check + `burst_send_capture` | `FACT` (code) |
| CPU → FFT | `spectrum*.c/h`, S3 `s3_fft_rnd.S` | `FACT` (code exists) |
| CPU → USB/UART | `burst_serial`, protocol.md | `FACT` |
| S31 PARLIO DMA path | `docs/s31-streaming.md` | `FACT` (upstream docs) — **separate** from SRAM dump |

## S3-specific modes

| Mode | Path summary | Status |
|------|--------------|--------|
| Snapshot CAP | one-shot dump → buffer → host | `FACT` code |
| SPEC continuous | ring dump + selective FFT windows → `SPC1` frames | `FACT` docs/code refs |
| IQS | ring @16 MS/s → FIR/decimate core1 → `IQS1` frames | `FACT` docs |

DMA: **not** used for classic SRAM dump path (`FACT` absence in S3 snapshot code). S31 streaming **does** use PARLIO DMA (`FACT` docs).
