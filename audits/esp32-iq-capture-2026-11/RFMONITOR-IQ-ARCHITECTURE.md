# RFMonitor ↔ IQ Architecture — Conflicts & Transport

```yaml
audit: esp32-iq-capture-2026-11
updated: 2026-11-29
```

## Can CAP16 live inside RFMonitor firmware?

**Desk answer: No for v1 (REJECTED as product path).**

| Requirement | RFMonitor reality | CAP16/esp-sdr |
|-------------|-------------------|---------------|
| Dump engine + SRAM bank | Absent (**FACT**) | Present @ pin (**FACT** A-121) |
| Radio ownership | STA + WiFi scan + NimBLE; sequential (`tickScans` stops BLE while WiFi busy) | Exclusive dump during CAP |
| Coexistence scan+IQ | Would need full radio handoff + stack teardown | Not designed for Arduino WiFi/NimBLE |
| Transport | HTTP JSON / SSE | ASCII + binary CRC over UART/USB |

Porting `dactrig`/`adctrig` into Arduino RFMonitor = **new dump firmware project**, not an extension. That contradicts A-124 Phase-0 “no FW rewrite” and A-121 SoT.

## Coexistence hypotheses

| Mode | Status |
|------|--------|
| Same process: continuous env scan + CAP16 | **REJECTED** (desk) — radio + stack conflict |
| Same process: pause scans, call dump regs ad-hoc | **HYPOTHESIS / high risk** — undoc regs + WiFi still initialized; unproven; out of v1 |
| Same board: OTA/image swap rfmonitor ↔ esp-sdr | **INFERENCE** operationally feasible (OTA exists); roles exclusive in time |
| Two boards: rfmonitor + esp-sdr IQ | **FACT** lab-compatible pattern |

## Transport variants

| # | Path | Throughput fit for CAP16 burst | Integrity | Effort | Architecture fit | Verdict |
|---|------|--------------------------------|-----------|--------|------------------|---------|
| 1 | ESP → HTTP RFMonitor API → C# | Burst size OK (~8 KiB @4096 CAP16) **IF** samples exist in FW | JSON base64 bloat / fragmentation risk | High (must add CAP to FW first) | **Poor** — wrong FW | **REJECTED** until dump in FW |
| 2 | ESP → USB CDC → C# | Proven A-121 style | CRC line protocol | Low on esp-sdr | **Best** for IQ instrument | **Preferred** |
| 3 | RFMonitor API → IQCAP | Same as 1 | Session JSON ≠ IQCAP | Medium | Confuses SoT | **REJECTED** for sample path |
| 4 | Dedicated binary channel in RFMonitor | Possible later | Needs new proto | High | Still needs dump engine | **Deferred** |

**FACT:** S3 build disables USB CDC on boot (`platformio.ini` `ARDUINO_USB_CDC_ON_BOOT=0`) — conflicts with A-121 native-USB preference even before dump integration.

## IQCAP vs MeasSession

| | MeasSession | IQCAP |
|--|-------------|-------|
| Payload | Score/RSSI/motion scalars | Wire IQ bytes |
| Size | hundreds of small samples | thousands of int8 pairs / burst |
| Epistemic | Environment assessment | RF waveform forensics |

**Recommendation:** Keep IQCAP **outside** MeasSession. Optional later: session export field `iqcap_refs: [{hash, path, freq, rate}]` — **not v1**.

## Web-UI for Spectrum/Waterfall?

| | |
|--|--|
| Direct integrate into RFMonitor UI | **NOT recommended for v1** — different UX/data rate; would pull dump into FW |
| C# host plots | **Recommended** — A-124 `HOST-PLAN.md` |
| Soft link | UI button “open last IQCAP on PC” — future |

## A-2026-123 TX loopback

```text
.88 esp-sdr OR TX FW (A-123) → RF → 2nd S3 esp-sdr RX → C# A-124
```

RFMonitor can run on a **third** node for environment context during TX tests — valuable, but **orthogonal** to IQ verify.
