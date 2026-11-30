# DECISION — RFMonitor reuse vs A-124 for IQ Capture

```yaml
updated: 2026-11-29
recommendation: B_with_soft_hybrid
```

## RECOMMENDATION

**B — Keep `esp32-iq-capture` (A-2026-124) separate**, with a **soft Hybrid** only at the *product* layer:

| Layer | Owner |
|-------|--------|
| CAP16 acquisition firmware | **esp-sdr@3ab3b65** (A-121) — **not** RFMonitor |
| C# host / IQCAP / FFT / Spectrum / Waterfall / IQ | **`esp32-iq-capture`** |
| WLAN/BLE env monitor / sessions / Hub / Web UI | **`esp32.rfmonitor`** — unchanged purpose |

**Reject Option A** (fold IQ into RFMonitor firmware/UI as primary path).  
**Reject “hard Hybrid”** (CAP16 dump + HTTP/SSE inside RFMonitor process).

### Soft Hybrid (allowed later, not v1)

- Same lab silicon `.88` with **firmware image swap** (env ↔ CAP16), or a second S3.
- Optional future: RFMonitor *triggers* or *labels* a capture session ID that points to an **external IQCAP file** — metadata link only, samples stay out of RFMonitor JSON/SSE.
- Optional future: Hub inventory lists both roles — still two firmwares.

### Explicitly NOT in RFMonitor

- CAP16 modem dump / ring → host path  
- IQCAP writer / FFT / waterfall / constellation  
- Continuous or burst IQ over HTTP/SSE  
- dBm / calibrated power claims  
- BLE-specific capture code as architecture prerequisite  

---

## Closing answers

### 1. Morgen RX-01: C# in RFMonitor oder A-124 eigenständig?

**`esp32-iq-capture` bleibt eigenständig.**  
C#-IQ-Capture-Code **nicht** in `esp32.rfmonitor` integrieren.

RFMonitor hat keinen CAP16-Pfad, USB CDC ist auf S3 abgeschaltet, und Radio gehört dem STA/NimBLE-Scan — das kollidiert mit A-121 exclusivity (siehe `RFMONITOR-REUSE-FORENSICS.md`, `RFMONITOR-IQ-ARCHITECTURE.md`).

### 2. Kleinste Architekturänderung → IQ-Messinstrument

```
bereits:  RFMonitor (env)  +  A-121 CAP16 auf .88 (esp-sdr)
kleinste Δ:  A-124 C# Host  CAP16 → IQCAP → FFT → Spectrum/Waterfall/IQ
```

Kein RFMonitor-Firmware-Merge. Kein Continuous-80-MS/s. Kein dBm.  
Flash esp-sdr für Capture-Fenster; RFMonitor-Image danach wiederherstellen wenn Env-Monitor nötig.

---

## Evidence tags

| Statement | Tag |
|-----------|-----|
| RFMonitor ≠ CAP16 dump | **FACT** (`RFMONITOR-REUSE-FORENSICS`) |
| CDC off on rfmonitor-s3 | **FACT** (`ARDUINO_USB_CDC_ON_BOOT=0`) |
| Concurrent scan+IQ same process | **REJECTED** for v1 |
| HTTP/SSE for CAP16 bulk | **REJECTED** for v1 |
| Soft hybrid (swap / later metadata link) | **INFERENCE** — product, not code merge |
| Port dump into Arduino RFMonitor | **HYPOTHESIS** — high cost, out of scope |

## Artefacts

- `RFMONITOR-REUSE-FORENSICS.md`
- `RFMONITOR-IQ-ARCHITECTURE.md`
- `RFMONITOR-VS-A124.md`
- this file
- Phase-0: `PHASE0-FORENSICS.md`, `RAW-DECISION.md` (IQ path unchanged)
