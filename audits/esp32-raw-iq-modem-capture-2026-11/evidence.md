# Evidence — esp32-raw-iq-modem-capture-2026-11

```yaml
audit: esp32-raw-iq-modem-capture-2026-11
started: 2026-11-29
upstream_pin: ESPARGOS/esp-sdr@3ab3b65bb62f2d9427ee33c2c3b627427e729294
local_tree: work/upstream/esp-sdr  # gitignored; regenerate via clone
environment: desk
note: >
  Desk evidence = reproducible from pinned upstream source.
  MEASURED requires Lab section below. Do not promote doku-only to MEASURED.
```

## Desk — Primary code / docs

| ID | Claim (Kurz) | Status | Quelle |
|----|--------------|--------|--------|
| `EVID-IQ-2026-11-29-001` | ESPARGOS bezeichnet den Mechanismus als **dump engine** (undocumented debug block); Normalpfad = ADC → Wi‑Fi/BT modem; Bypass → SRAM → CPU | `FACT` (upstream docs) | `docs/how-it-works.md` |
| `EVID-IQ-2026-11-29-002` | Herkunft laut ESPARGOS: ESP-IDF `librftest.a` Funktion `adctrig` + Disassembly + Board-Versuche; Register **Namen** sind ESPARGOS-eigene Labels | `FACT` (author claim in repo) | `docs/how-it-works.md` L3–6 |
| `EVID-IQ-2026-11-29-003` | Ursprüngliche Espressif-Nutzung = Factory RF test recording — **nicht** unabhängig in diesem Audit verifiziert | `HYPOTHESIS` | `docs/how-it-works.md` L16–18 |
| `EVID-IQ-2026-11-29-004` | S3 Snapshot: `IQ_BUFFER=0x3fcd0000`, `IQ_WORDS=16380`, `SRAM_OWNER_REG=0x600c101c`, dump ctrl `0x60033d5c`, lane `0x60033d90` | `FACT` (code) | `main/targets/esp32s3/receiver.c` |
| `EVID-IQ-2026-11-29-005` | Capture-Start: fill marker `0xa5a0055a` → set owner → write lane → ctrl enable+count → pulse bit19 → wait done bit18 → restore | `FACT` (code) | S3 `capture()`; mirrored C3/docs |
| `EVID-IQ-2026-11-29-006` | Sample word: I[9:0] signed, Q[19:10] signed, gain index[27:20], [31:28] unused (ESPARGOS layout) | `FACT` (upstream docs+packing code path) | `docs/how-it-works.md` L104–118; CAP16/CAP20 |
| `EVID-IQ-2026-11-29-007` | Max burst 16380 words × 4 B = 65520 B; @80 MS/s ≈ 204.75 µs capture window (math) | `FACT` (code+math) | `IQ_WORDS`; calc |
| `EVID-IQ-2026-11-29-CONT` | Continuous = circular dump + bank rotation; FFT uses only a share of samples; UART spectra = gapped snapshots | `FACT` (upstream docs+code refs) | README footnote¹; `ring_capture.c`; `docs/spectrum.md` |
| `EVID-IQ-2026-11-29-FFT` | On-chip SPEC: 256–2048 bins; S3 continuous spectra require native USB; power codes = quantized dB in Q15/Hann domain | `FACT` (upstream docs) | `docs/spectrum.md` |
| `EVID-IQ-2026-11-29-IQS` | S3 IQS: ring @16 MS/s → filter/decimate core1 → 15.625–250 kS/s over USB; not raw 80 MS/s host stream | `FACT` (upstream docs) | `docs/iq-stream.md` |
| `EVID-IQ-2026-11-29-TXA` | Public esp-sdr firmware is receive-only; TX code withheld per README | `FACT` (upstream README) | README |
| `EVID-IQ-2026-11-29-RATE` | S3 advertised rates in LIMITS/build: 80/40/16 MS/s (`burst_limits.h`) | `FACT` (code) | `main/common/burst_limits.h` |
| `EVID-IQ-2026-11-29-MATRIX` | `firmware-targets.json` lists supported targets incl. S3; S31/S31-stream preview; P4 absent | `FACT` (code) | `firmware-targets.json` |
| `EVID-IQ-2026-11-29-HEISE` | Heise article is secondary journalism — not used as technical SoT in this audit | `FACT` (policy) | Audit scope |
| `EVID-IQ-2026-11-29-LIBRF` | Independent confirmation that IDF `librftest.a::adctrig` matches dump-engine register writes | `UNKNOWN` | reason: `implementation_unknown` — IDF blob not yet audited here |

## Lab — MEASURED (2026-11-29, ESP32-S3 .88)

Artefacts: [`lab/2026-11-29-s3-88/`](lab/2026-11-29-s3-88/) · scorecard [`LAB-RUN-RESULT.md`](lab/2026-11-29-s3-88/LAB-RUN-RESULT.md)

| ID | Claim | Status | Notes |
|----|-------|--------|-------|
| `EVID-IQ-LAB-S3-ID` | Board `.88` = ESP32-S3 rev v0.1, MAC `68:b6:b3:29:33:9c`, 8 MB flash, 2 MB PSRAM; COM `/dev/ttyACM0` `1a86:55d3`; native USB `303a:1001` same MAC | `MEASURED` | `PHASE1-BOARD.md` |
| `EVID-IQ-LAB-S3-FW` | Flashed CI artifact `firmware-esp32s3` @ pin `3ab3b65` (IDF `25fe69f`); `VERSION?` echoes pin | `MEASURED` | `PHASE2-FIRMWARE.md`, FLASH.log |
| `EVID-IQ-LAB-S3-BOOT` | Boot/protocol OK on UART 2 Mbaud: `S3SDR 6 burst 16380` | `MEASURED` | |
| `EVID-IQ-LAB-S3-CAP` | `CAP16 4096 0` @ FREQ 2442: **3/3** CRC-valid; cap_us ≈53–60 µs (matches 4096/80e6) | `MEASURED` | `captures/cap16_r{1,2,3}_*` |
| `EVID-IQ-LAB-S3-IQ` | Payload consistent with protocol `(I,-Q)` int8; non-zero variance; 0% sat; unique pairs ≫1 | `MEASURED` | `analysis/iq_plausibility.json` — **not** protocol decode |
| `EVID-IQ-LAB-S3-SPEC` | On-chip SPEC on UART → `ERR transport`; SPECINFO `transports:["USB"]` | `MEASURED` (negative) | prior — USB-only |
| `EVID-IQ-LAB-ACM1-HOST` | Pre-fix: `cdc_acm`+sysfs `ttyACM1` but no `/dev` in LXC (no udevd) | `MEASURED` | `ACM1-DIAGNOSIS.md` |
| `EVID-IQ-LAB-ACM1-BLOCK` | Pre-fix: SPEC blocked by missing `/dev` node | `MEASURED` | superseded for path after host fix |
| `EVID-IQ-LAB-ACM1-FIX` | Host `.108` CT100: `dev6: path=/dev/ttyACM1`; stale usb `043` removed | `MEASURED` | `ACM1-FIX-AND-SPEC.md` |
| `EVID-IQ-LAB-ACM1-OPEN` | `/dev/ttyACM1` opens; `TRANSPORT USB 0`; INFO/VERSION match pin | `MEASURED` | |
| `EVID-IQ-LAB-S3-SPEC-USB` | SPEC×2 native USB: 1706/1706 CRC frames each @ 256/80e6; FREQ 2442 & 2412; SPECEND 0 | `MEASURED` | `SPEC-RESULT.json` |
| `EVID-IQ-LAB-S3-HOSTFFT` | Host FFT of CAP16 shows DC + non-flat spectrum (supplemental; ≠ firmware SPEC) | `MEASURED` | `analysis/host_fft_from_cap16.json` |
| `EVID-IQ-LAB-S3-NEG` | Negative: tune outside PLL lock | `UNKNOWN` | not run this session |
| `EVID-IQ-LAB-CORR-BT` | RF↔BT correlation | `UNKNOWN` | out of scope this run |

## Rejected / superseded (from verification)

| ID | Statement | Status | Basis |
|----|-----------|--------|-------|
| `EVID-IQ-2026-11-29-REJ-80HOST` | Continuous capture = lossless 80 MS/s I/Q to PC over USB Serial/JTAG | `REJECTED` | README¹ + iq-stream/spectrum docs |
| `EVID-IQ-2026-11-29-REJ-TUNE` | Accepting FREQ 100–6000 MHz ⇒ physical RX across that range | `REJECTED` | README PLL lock caveat; rx-controls |
| `EVID-IQ-2026-11-29-REJ-JTAG` | „Debug path“ = CPU JTAG/GDB debugging | `REJECTED` | Taxonomy; dump engine ≠ JTAG |

## Wissens-Chronik

| Datum | Ereignis |
|-------|----------|
| 2026-11-29 | Kampagne gestartet; esp-sdr@3ab3b65 shallow clone; Desk Phase 0 artefacts |
| 2026-10-11 | Prior foreign desk A-2026-031 (nicht SoT für MEASURED) |
