# RFMonitor vs A-2026-124 — Boundary Comparison

```yaml
updated: 2026-11-29
```

## Project intents (SoT)

| | esp32.rfmonitor | A-2026-124 esp32-iq-capture |
|--|-----------------|------------------------------|
| Intent | RF-/WLAN-/BLE-**Environment-Monitor** | Raw-IQ **Capture & Analysis Instrument** |
| Sheet | `rf-environment-monitor` (≠ SA) | `esp32-undoc-iq-rx` + viz |
| Firmware | Arduino RFMonitor | esp-sdr@3ab3b65 (reuse) |
| Host | Embedded Web + Hub + Python tools | C# CAP16/IQCAP/FFT |
| Lab board `.88` | Supported (`rfmonitor-s3`) | Same silicon; **different image** when capturing |

Phase-0 A-124 assumed dedicated esp-sdr + C#. RFMonitor forensics **do not overturn** that for the IQ path; they show RFMonitor is a strong **sibling product**, not the CAP16 backend.

## Decision matrix

| Criterion | A RFMonitor extend | B A-124 separate | C Hybrid* |
|-----------|--------------------|------------------|-----------|
| Code-Reuse (IQ) | Low — no CAP16 code | High — A-121 path | High on analysis; zero on dump-in-RFMon |
| Firmware complexity | **Very high** (port dump + coexist) | Low (keep pin) | Low if no merge |
| RF resources | Conflict STA/NimBLE vs dump | Exclusive esp-sdr | Exclusive during IQ |
| USB/Transport | CDC off; HTTP JSON | UART/USB CAP16 | Same as B for IQ |
| IQ throughput | Blocked until dump exists | Burst CAP16 proven | Burst CAP16 |
| Session reuse | Tempting but wrong payload | IQCAP own SoT | Soft refs only |
| Web-UI reuse | Charts ≠ spectrum | New C# plots | Keep RFMon UI for env |
| C# integration | Awkward (HTTP-first) | Natural Serial | Natural Serial |
| A-121 compatibility | Breaks unless rewrite | **Direct** | **Direct** |
| A-122 compatibility | Poor | IQCAP feed | IQCAP feed |
| A-123 compatibility | Env only | TX→RX IQ verify | TX→RX IQ + optional env node |
| Testability | Coupled regressions | Isolated instrument | Isolated + optional coupling |
| Maintainability | Blurs Pflichtheft | Clear boundaries | Clear if hybrid defined narrowly |
| Project boundary | Violates “not SA” README | Matches A-124 | Matches if RFMon stays env |
| Extensibility | Overloaded node | Clean instrument growth | Best of both **without merge** |

\*Hybrid here means: **esp-sdr + A-124 C# for IQ**; RFMonitor stays env monitor (other board / other time). Not “CAP16 inside RFMonitor”.

## Pros of “one platform” — addressed

| Claimed advantage | Reality |
|-------------------|---------|
| Same hardware `.88` | Same chip; **images conflict** — OTA swap or dual boards |
| Existing UI | Wrong viz domain for IQ v1 |
| Existing session | Wrong sample type |
| Less projects | False savings if FW becomes unmaintainable |
| Shared history | Optional later refs — not sample merge |
