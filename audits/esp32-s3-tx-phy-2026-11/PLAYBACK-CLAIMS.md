# Raw-I/Q Playback — Claims A–M (Desk Phase 1)

```yaml
audit: esp32-s3-tx-phy-2026-11
rule: No claim implies another. MEASURED only after own Lab.
detail: PHASE1-FORENSICS.md
```

| ID | Aussage | Desk | Own Lab |
|----|---------|------|---------|
| **A** | Spezieller IQ/DAC-Playback | **FACT (code)** | — |
| **B** | RF-TX aktiviert | **HYPOTHESIS** (author) | offen |
| **C** | I/Q unabhängig | **FACT (code)** | offen |
| **D** | Arbitrary complex | **INFERENCE** code; RF gated | offen |
| **E** | Sample-Ort bank2 | **FACT (code)** | — |
| **F** | Start via PLAY run/done | **FACT (code)** | — |
| **G** | dactrig = PLAY engine | **FACT (code/disasm)** | — |
| **H** | NCO bit18 clear nötig | **INFERENCE** | offen (with/without test) |
| **I** | Rate 40/80 | **INFERENCE** | offen |
| **J** | 16384 complex words | **FACT (code+math)** | — |
| **K** | Burst; HW loop CONFLICT; refill REJECTED | **INFERENCE/CONFLICT/REJECTED** | offen |
| **L** | ESP32-S3 | **FACT (code scope)** | `.88` offen |
| **M** | RF-Ausgang belegt | **INFERENCE** author only | offen |

Minimal Lab: `LAB-IQ-MINIMAL.md` IQ-01…05 — **kein BLE**.
