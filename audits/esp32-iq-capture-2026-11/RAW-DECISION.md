# Phase-0 Decision — A-2026-124

```yaml
updated: 2026-11-29
```

## Leitfrage

> Wie wenig Software brauchen wir, um den ESP32-S3-Modem-IQ-RX-Pfad als eigenes HF-Messfrontend zu nutzen?

## Antwort (Desk)

```text
KEEP:  esp-sdr S3 burst firmware @ 3ab3b65 (dump engine + CAP16 + CRC)
WRITE: minimal C# serial client + decoder + IQCAP + FFT/plots
SKIP:  esp-web-sdr, Soapy, GNU Radio (v1), new dump firmware, continuous 80 MS/s stream
```

**Wie wenig:** Ein Host-Client auf dem **bereits bewiesenen** Protokoll — keine Neuerfindung des IQ-Dump-Pfads.

## RFMonitor boundary (2026-11-29 forensics)

Phase-0 **confirmed**, not overturned:

```text
KEEP:  esp-sdr CAP16 path (not rfmonitor Arduino FW)
KEEP:  A-124 C# host as separate project
SKIP:  folding IQ into esp32.rfmonitor (Option A REJECTED)
SOFT:  image-swap / dual-board with rfmonitor for env context only
```

See `DECISION.md`, `RFMONITOR-REUSE-FORENSICS.md`.

## Next

1. Implement C# CAP16 CRC path (`HOST-PLAN.md`)  
2. IQCAP save/load  
3. Spectrum (dBFS)  
4. Lab RX-01…04  
5. Hook A-2026-123 IQ-01…05  

## Status boxes

```text
[x] Layer split documented
[x] Reuse matrix filled
[x] Protocol subset frozen (draft)
[x] IQCAP draft
[x] RFMonitor reuse forensics + boundary decision
[ ] Host code
[ ] Lab MEASURED with new host
```
