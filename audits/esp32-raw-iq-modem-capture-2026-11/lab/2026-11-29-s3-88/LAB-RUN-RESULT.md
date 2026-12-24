# Lab run result — 2026-11-29 (ESP32-S3 .88)

```yaml
audit: esp32-raw-iq-modem-capture-2026-11
audit_id: A-2026-121
board: ESP32-S3 .88
firmware: esp-sdr@3ab3b65 (CI artifact firmware-esp32s3)
```

## Scorecard

| Check | Result |
|-------|--------|
| **Board** | ESP32-S3 .88 · MAC `68:b6:b3:29:33:9c` · rev v0.1 · 8 MB flash · 2 MB PSRAM |
| **Firmware** | `esp32s3` CI artifact @ `3ab3b65` / IDF `25fe69f` |
| **Commit** | `3ab3b65bb62f2d9427ee33c2c3b627427e729294` |
| **BOOT** | **PASS** — `INFO` → `S3SDR 6 burst 16380`; `VERSION?` matches pin; `TRANSPORT UART 2000000` |
| **CAP16** | **PASS** — 3/3 CRC-valid (`CAP16 4096 0` @ FREQ 2442) |
| **RAW DATA** | **PASS** — 8192 B each; distinct SHA-256; saved under `captures/` |
| **I/Q INTERPRETATION** | **PASS** (protocol-consistent) — `(I,-Q)` int8; non-degenerate stats; not claimed as BT/Wi‑Fi IQ |
| **SPEC (on-chip)** | **PASS** — after CT100 `dev6=/dev/ttyACM1`; 2/2 runs, 1706/1706 CRC `SPC1` @ USB |
| **Host FFT from CAP16** | **PASS (supplemental)** — not firmware SPEC |
| **REPRODUCIBILITY** | CAP16 **3/3**; SPEC **2/2** |
| **C-IQ-008** | **FACT** (narrow) — unchanged |
| **C-IQ-011** | **FACT** — on-chip SPEC over native USB |

## ACM1 follow-up (resolved)

Diag: [`ACM1-DIAGNOSIS.md`](host-usb/ACM1-DIAGNOSIS.md) → Fix+SPEC: [`ACM1-FIX-AND-SPEC.md`](host-usb/ACM1-FIX-AND-SPEC.md)

## NEXT

Stop here per scope. Later: optional RF↔protocol correlation — **not** started automatically.
