# PoC plan — existing ESP32-S3 first

```yaml
audit: esp32-raw-iq-modem-capture-2026-11
hardware_policy: no new purchases before this PoC
```

## Goal

Reproduce **CAP** and **SPEC** on a lab S3 over native USB; record reproducibility metadata; run ≥1 negative test.

## Preconditions

| Check | Status |
|-------|--------|
| Identify board (module, USB-JTAG vs UART-only) | offen — host has `/dev/ttyACM0`, `/dev/ttyUSB0` (identity TBD) |
| Build esp-sdr profile `esp32s3` @ pin `3ab3b65` with matching IDF ref from `firmware-targets.json` | offen |
| Or flash release image from espargos installer (document exact build id) | alternativ |
| Host tools: serial @ protocol baud; optional WebSDR | offen |

## Protocol sequence (happy path)

1. `INFO` / identity line  
2. `FREQ 2442` (or channel in-lock)  
3. `GAIN` / `LIMITS?`  
4. `CAP16 4096 0` → save payload + CRC  
5. `SPEC …` continuous short run → save `SPC1` frames  
6. Optional `IQS` if USB native confirmed  

Artefacts → `lab/` with naming `YYYYMMDD-s3-<board>-<cmd>.{bin,log,json}`.

## Repro metadata (mandatory for FACT→MEASURED)

Chip · Board · Rev · FW commit · IDF · sdkconfig · freq · rate · gain · BW · capture length · transport · host OS · tools · raw files · analysis script · result.

## Negative tests (pick ≥1 early)

| # | Test | Expect |
|---|------|--------|
| N1 | `FREQ` far outside lock (e.g. 100 MHz) | no meaningful RF / documented error or empty spectrum — still protocol-ok |
| N2 | CAP with n > IQ_WORDS | `ERR` |
| N3 | SPEC over UART if only UART | gaps / no continuous |
| N4 | Concurrent STA Wi‑Fi + capture | document interference / failure mode |

## Correlation experiment (Phase 2 — after CAP/SPEC green)

```text
BT advertiser (known interval)
   ├─► bt-analyzer / HCI timestamp
   └─► ESP-SDR SPEC/IQ energy @ 2.4 GHz
```

Success = temporal correlation evidence, **not** full PHY decode.

## Kill linkage

See README Kill-Kriterien H1.
