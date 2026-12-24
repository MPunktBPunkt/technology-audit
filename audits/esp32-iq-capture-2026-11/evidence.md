# Evidence — A-2026-124

```yaml
audit_id: A-2026-124
updated: 2026-11-29
```

## Prior (A-2026-121 / 122) — not re-proven here

| ID | Kurz | Status |
|----|------|--------|
| `EVID-IQ-LAB-S3-CAP` | CAP16 3/3 CRC on `.88` | MEASURED |
| `EVID-IQ-LAB-S3-SPEC-USB` | SPEC on native USB | MEASURED |
| `EVID-IQ-LAB-S3-HOSTFFT` | Host FFT supplemental | MEASURED |
| `EVID-IQ-LAB-S3-IQ` | (I,-Q) plausibility | MEASURED |
| `EVID-PHY-REAL-AA` | Real RF AA from CAP16 | FACT (A-122) |

## Desk — this campaign

| ID | Kurz | Status | Quelle |
|----|------|--------|--------|
| `EVID-CAP-2026-11-29-PROTO` | protocol.md CAP16 `(I,-Q)` + CRC32 + rate table | FACT (upstream) | desk/esp-sdr@3ab3b65 |
| `EVID-CAP-2026-11-29-REUSE` | Reuse matrix: FW keep / host rewrite | FACT (decision) | REUSE-MATRIX.md |
| `EVID-CAP-2026-11-29-LAYERS` | Layer split HW/FW/protocol/host/viz | FACT (analysis) | PHASE0-FORENSICS.md |

## Lab — pending

Host tool MEASURED IDs to be added after Phase 1 implementation.
