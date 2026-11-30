# RFMonitor Reuse Forensics — A-2026-124

```yaml
audit: esp32-iq-capture-2026-11
subject: MPunktBPunkt/esp32.rfmonitor
pin: afcd137 (local /home/martin/projects/rfmonitor)
board_lab: ESP32-S3 .88 (rfmonitor-s3 env)
updated: 2026-11-29
epistemic: Desk code forensics — no new Lab MEASURED
```

## Technical map

```text
RFMonitor (Arduino/PIO, not esp-sdr)
├── RF acquisition      WiFi.scanNetworks async + NimBLE Adv scan
├── scan scheduling     App::tickScans / radioTick; sequential radio use
├── measurement model   Observation → Derived → Assessment (RfAnalyzer/RfScore)
├── buffers             ApRecord/BleRecord arrays; HistoryStore; MeasSession rings
├── session model       MeasSession score/RSSI/motion samples + phases A–G
├── export              JSON /api/session/export (+ light motion)
├── HTTP API            WebServer :80 — /api/rf|wifi|ble|session|location|…
├── SSE                 /events — status push
├── Web UI              UiPages.h embedded HTML/JS (charts, score, motion Δ)
├── USB/serial          Serial 115200 debug; ARDUINO_USB_CDC_ON_BOOT=0 on S3
├── ESP-Hub             HubClient heartbeat fwType=rfmonitor
└── host tooling        tools/rf-characterize, rf-motion-characterize, score replay
```

**FACT:** No CAP16 / dump-engine / Raw-I/Q / FFT-spectrum-analyzer path exists in this tree (`rg` over `src/` — zero hits for CAP16, esp-sdr, IQ dump regs).

## Per-area reuse rating

| Area | Rating | Evidence | Notes for IQ |
|------|--------|----------|--------------|
| RF acquisition | **CONFLICT** | `RfScanner.cpp` `WiFi.scanNetworks`; `BleTracker.cpp` NimBLE | Stack owns radio for STA+scan; dump engine needs exclusive PHY (A-121) |
| scan scheduling | **NOT REUSABLE** for IQ | Dual-core `rfwork` vs Web | IQ needs pause/stop of scans + different FW image |
| measurement model | **NOT REUSABLE** | Score/RSSI proxies | Different epistemics; sheet `rf-environment-monitor` explicitly ≠ spectrum SA |
| buffers | **REUSE WITH EXTENSION** (meta only) | `HwCaps::alloc` PSRAM | Could store *pointers/hashes* to IQCAP later — not sample rings |
| session model | **REUSE WITH EXTENSION** (orchestration) | `MeasSession` JSON export | Could *reference* IQCAP id/timestamp; must not embed 80 MS/s IQ |
| export | **REUSE WITH EXTENSION** | `/api/session/export` JSON | Good for env context; wrong for binary CAP16 |
| HTTP API | **DIRECT REUSE** (lab ops) | `App.cpp` routes | Useful for status; poor primary IQ binary path |
| SSE | **NOT REUSABLE** for IQ payload | status strings | Bandwidth/semantic mismatch |
| Web UI | **NOT REUSABLE** as IQ analyzer v1 | RSSI/score charts | Spectrum/IQ plots belong in A-124 host |
| USB/serial | **CONFLICT** | `ARDUINO_USB_CDC_ON_BOOT=0` | A-121 CAP16 path uses UART/USB CDC protocol on esp-sdr |
| ESP-Hub | **DIRECT REUSE** (unchanged role) | Hub contract | Keep env telemetry separate from IQ instrument |
| host tooling | **DIRECT REUSE** (env campaigns) | Python characterize | Parallel to C# IQ tool — different SoT |

## Stack collision (critical)

| RFMonitor | A-121 CAP16 instrument |
|-----------|------------------------|
| Framework Arduino + NimBLE + WiFiManager | esp-sdr IDF burst firmware @ `3ab3b65` |
| Radio: STA + WiFi scan + BLE scan | Radio: dump engine exclusive during CAP |
| Transport: HTTP/SSE/Hub JSON | Transport: line protocol + binary DATA+CRC |
| Session: score/RSSI samples | Session: IQCAP wire bytes + FFT |

**INFERENCE:** Simultaneous “normal RFMonitor monitoring” + “CAP16 IQ capture” **in one firmware process** is not supported by either codebase today and is **rejected for v1** as an integration target.

## Resources (S3 env)

| Resource | RFMonitor use | IQ implication |
|----------|---------------|----------------|
| Dual-core | Core0 scans, Core1 Web (**FACT** `App::startRadioWorker`) | Does not free radio for dump engine |
| PSRAM | History/AP/BLE caps (**FACT** `HwCaps`, `HARDWARE.md`) | Does not provide CAP16 path |
| USB CDC | **off** on S3 build | Opposite of esp-sdr native USB preference |
| Flash/partitions | Arduino app + SPIFFS/OTA | Different image than esp-sdr |

## Smallest path to IQ instrument

```text
Do NOT merge CAP16 into rfmonitor FW.
Flash esp-sdr@3ab3b65 for capture sessions (A-121).
Run A-124 C# host: CAP16 → IQCAP → Spectrum.
Keep rfmonitor as env monitor on another board or after OTA swap.
```
