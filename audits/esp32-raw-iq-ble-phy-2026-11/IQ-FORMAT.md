# IQ-FORMAT — CAP16 / ESP-SDR characterization (A-2026-122)

Source of truth: A-2026-121 lab `audits/esp32-raw-iq-modem-capture-2026-11/lab/2026-11-29-s3-88/` + dump protocol docs. Do not collapse “80 MS/s” into one rate.

## Field matrix

| Property | Value | Tag |
|----------|-------|-----|
| Sample count (lab default) | 4096 complex pairs | **FACT** (CAP16 runs) |
| Max sample count (engine) | 16380 (protocol/docs) | **FACT** / confirm against `3ab3b65` |
| I/Q order | I then Q per sample | **FACT** |
| Sign convention | Stored as **(I, −Q)** int8 | **FACT** (A-2026-121 interpretation) |
| Bit width | int8 per component | **FACT** |
| Scaling | Full-scale int8; absolute dBm **UNKNOWN** | — |
| Internal capture rate | 16 / 40 / 80 MS/s selectable | **FACT** (modem dump) |
| Stored sample rate | Same as commanded capture rate (no host decimation in CAP16) | **INFERENCE** from dump path |
| Effective I/Q rate | = capture rate for CAP payload | **INFERENCE** |
| Decimated IQS output | ≤250 kS/s (bridge / IQS) — **different path** | **FACT** |
| Capture duration (4096 @ 80e6) | 51.2 µs | **MEASURED**/math |
| Capture duration (16380 @ 16e6) | 1023.75 µs | **MEASURED**/math |
| Buffering | Snapshot fill then USB frame + CRC | **FACT** |
| Timestamp | Host receive time; on-wire sample clock index for IQS1 (bridge); CAP absolute RF time **UNKNOWN** | mixed |
| Frequency / tuning | Commanded CF (lab: 2442 / 2412 MHz SPEC) | **FACT** |
| Capture repetition | Host re-issue CAP; gaps between captures | **FACT** |
| Continuity inside CAP | Contiguous samples for `n` | **INFERENCE** (single dump buffer) |
| Gap across CAPs | Yes — not continuous RF | **FACT** |
| CRC | Frame CRC validated 3/3 lab | **FACT** |
| Header | Dump framing (CAP16) | **FACT** |
| Transport | USB Serial/JTAG native ACM | **FACT** |
| Endianness | int8 pairs — endian N/A for bytes; multi-byte header LE **UNKNOWN**/check | — |

## Rates — do not conflate

| Concept | CAP16 path | IQS / bridge path |
|---------|------------|-------------------|
| RF front-end clock | 16/40/80 MS/s | 16 MS/s then DDC |
| Host-visible I/Q rate | = CAP rate for `n` samples | ≤250 kS/s |
| BLE 1M need | ≥~2 MS/s preferred; 16 MS/s CAP OK if window long | **Insufficient** |

## Snapshot vs BLE packet (desk)

| Window | Duration | vs ADV ~176–376 µs | Tag |
|--------|----------|--------------------|-----|
| 4096 @ 80 MS/s | 51 µs | Too short for full ADV | **INFERENCE** → default window **not enough** |
| 16380 @ 80 MS/s | 205 µs | Borderline / short ADV only | **INFERENCE** |
| 16380 @ 40 MS/s | 410 µs | Plausible for ADV | **INFERENCE** |
| 16380 @ 16 MS/s | 1024 µs | Comfortable for one ADV | **INFERENCE** |

**C-PHY-006:** default A-2026-121 CAP size **does not** prove snapshot sufficiency; **longer CAP @ 16 MS/s** is the first lab experiment for Phase 6 — not continuous IQS.
