# Evidence — A-2026-125 (ESP32.esp-iq)

```yaml
audit_id: A-2026-125
updated: 2026-11-29
```

## Cross-referenced priors (not re-measured here)

| ID | Statement | Tag | Source |
|----|-----------|-----|--------|
| EVID-IQ-LAB-S3-CAP | CAP16 RX PASS on `.88` | FACT | A-2026-121 / C-IQ-008 |
| EVID-IQ-LAB-S3-SPEC-USB | On-chip SPEC PASS | FACT | A-2026-121 / C-IQ-011 |
| EVID-A124-RFM-SEPARATE | RFMonitor ≠ IQ backend | FACT/INFERENCE | A-2026-124 DECISION |
| EVID-WG-MODULE-PATTERN | WireGuard consumer = BaseModule + vendored core | FACT | esp32.wireguard tree |

## New evidence (this campaign)

| ID | Statement | Tag | Notes |
|----|-----------|-----|-------|
| EVID-IQMOD-REPO | GitHub `MPunktBPunkt/ESP32.esp-iq` scaffold exists | MEASURED after push | Phase 0 |
| EVID-IQMOD-DEFINE | `ESPHUB_ENABLE_IQ_MODULE` present in ProjectConfig | FACT (source) | Runtime pending |

## Rejected reopen attempts

Do not reopen without new lab evidence: continuous 80 MS/s host IQ; HTTP/SSE CAP16 bulk; RFMonitor hard hybrid.
