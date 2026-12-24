# Lab-Gates — A-2026-123

```yaml
audit: esp32-s3-tx-phy-2026-11
board_primary: ESP32-S3 .88 (MAC 68:b6:b3:29:33:9c)
note: >
  .88 currently runs esp-sdr@3ab3b65 from A-2026-121 — TX tests need
  flash of polar / tone / IQTEST images; restore/document FW after runs.
```

## Gate 0 — Legal / Setup

| Check | Status |
|-------|--------|
| Abgeschirmt / gedämpft / leitungsgebunden | Pflicht vor TX |
| Keine unnötige Freiraumabstrahlung | Pflicht |
| FW-Pin + `VERSION?` / build id geloggt | Pflicht |
| RX-Verify bereit (2. S3 / esp-sdr CAP oder Lab-SDR) | bevorzugt |

## Gate 1 — Polar TX (vor Raw-I/Q)

```text
S3 .88 Polar PHY → RF → independent RX (CAP16/SPEC or SDR)
```

Messungen min.: Frequenzgenauigkeit, Offset, Amplitudenstufen, Spektrum, Startup, Stabilität, Reset-Repro.  
Artefakt: `lab/<date>-polar/` mit config, RX config, timestamp, freq, amplitude, spectrum, capture hash.  
Claim: `C-TX-001`. **STOP und dokumentieren bei PASS.**

## Gate 2 — Wi‑Fi Tone TX

```text
S3 .88 Wi-Fi PHY test tone → RF → ESP-SDR RX
```

CW, Raster/5 MHz-Grid, optional 39 kHz-Offsets / 2-FSK zwischen zwei Tönen.  
Claim: `C-TX-002`. Ziel: zweiter unabhängiger S3-TX-Contract. **STOP bei PASS.**

## Gate 3 — TX→RX Loopback (optional, wenn 2× S3)

```text
S3-A TX → RF → S3-B RX → CAP16/SPEC
```

Bekannte TX-Freq, RX-CF, erwartetes Spektrum, gehashte Capture. Claim: `C-TX-003`.

## Gate 4 — Minimal Raw-I/Q Playback (erst nach Gate 1+2)

Siehe **`LAB-IQ-MINIMAL.md`** (IQ-01…05). Kein BLE.  
Desk-Vorbereitung: `PHASE1-FORENSICS.md` + `RAW-IQ-TX-STATUS.md`.  
Claims: `C-TX-005`…`C-TX-008` Lab. **STOP bei RF-PASS.**

## Gate 5 — Rate ladder + Seam

1 / 5 / 10 / 20 / 40 / 80 Msps soweit möglich: configured vs effective, images, buffer length, duration, underrun, seam.  
Claim: `C-TX-008`, `C-TX-009`. Fall C explizit zulassen.

## Gate 6 — Modulation / BLE (nur nach Gate 4 RF-PASS)

Phase-5 GFSK vector → IQ playback → RF → S3 RX → normalizer → decoder → CRC.  
Claims: `C-TX-010`, `C-TX-011`. **STOP bei CRC-PASS (Level 6).**

## Stop-Regel

Nach jedem klaren Meilenstein stoppen und dokumentieren. Nicht automatisch weiter.
