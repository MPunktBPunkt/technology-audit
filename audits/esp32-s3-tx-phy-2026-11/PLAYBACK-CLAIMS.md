# Raw-I/Q Playback — Claims A–M (Desk Phase 1)

```yaml
audit: esp32-s3-tx-phy-2026-11
rule: No claim implies another. MEASURED only after own Lab.
detail: PHASE1-FORENSICS.md
```

| ID | Aussage | Desk | Own Lab |
|----|---------|------|---------|
| **A** | Spezieller IQ/DAC-Playback | **FACT (code)** | — |
| **B** | RF-TX aktiviert | **FACT** (Phase 9 NCO path) | `.89`→`.88` |
| **C** | I/Q unabhängig | **FACT (code)** | tone A/B/C Lab |
| **D** | Arbitrary complex | **INFERENCE** code; RF gated | tones only so far |
| **E** | Sample-Ort bank2 | **FACT (code)** | — |
| **F** | Start via PLAY run/done | **FACT (code+Lab)** | Phase 9 PLAY |
| **G** | dactrig = PLAY engine | **FACT (code/disasm)** | — |
| **H** | NCO bit18 clear nötig | **FACT** (Phase 9 A/B) | NCO-OFF vs ON |
| **I** | Rate 40/80 | **INFERENCE** | 40 Msps used |
| **J** | 16384 complex words | **FACT (code+math)** | — |
| **K** | Burst; HW loop CONFLICT; refill REJECTED | **INFERENCE/CONFLICT/REJECTED** | offen |
| **L** | ESP32-S3 | **FACT** | `.89` TX / `.88` RX |
| **M** | RF-Ausgang belegt | **FACT** (Phase 9) | CAP16 peaks |

Minimal Lab: `LAB-IQ-MINIMAL.md` IQ-01…05 — **kein BLE**.
