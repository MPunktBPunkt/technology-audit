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

## Phase 1 MEASURED (ESP32.esp-iq 0.1.0)

| ID | Statement | Tag | Notes |
|----|-----------|-----|-------|
| EVID-IQMOD-REPO | GitHub `MPunktBPunkt/ESP32.esp-iq` exists | FACT | Phase 0+ |
| EVID-IQMOD-DEFINE | `ESPHUB_ENABLE_IQ_MODULE` in ProjectConfig + `IQ=` build override | FACT | source |
| EVID-IQMOD-VENDOR | Vendor pin 1.12.0 @ `8201975…`; `hub_base_sync check` CLEAN; 0 forks | FACT | consumer SYNC.md |
| EVID-IQMOD-BUILD-ON | S3 compile ON → `iq.0.1.0.iq1.esp32s3.bin` (1251504 B, sha256 `d6014691…`) | FACT | Phase1 validation |
| EVID-IQMOD-BUILD-OFF | S3 compile OFF → `iq.0.1.0.iq0.esp32s3.bin` (1247520 B, sha256 `d8a59c4a…`) | FACT | Phase1 validation |
| EVID-IQMOD-BIN-STRINGS | OFF bin lacks `[IQ]` / `iqEnabled` / `/api/iq`; ON bin contains them | FACT | `strings` compare |
| EVID-IQMOD-BOOT-ON | `.88` UART boot shows `[MOD] begin iq` + `[IQ] module enabled` + `targetSupported=1` | FACT | ACM0 log |
| EVID-IQMOD-BOOT-OFF | `.88` UART boot reaches `ready` without `[IQ]` / `[MOD] begin iq` | FACT | ACM0 log |
| EVID-IQMOD-HTTP-ON | `/api/iq/status` 200 `begun=true`; `/api/ui/tabs` includes `iq`; `/` gzip 200; hub_ok | FACT | curl on .88 |
| EVID-IQMOD-HTTP-OFF | `/api/ui/tabs` → `[]`; no IQ status JSON 200 | FACT | curl on .88 |
| EVID-IQMOD-HUB-HEAD | During Phase1 hub working HEAD `f8c9f93…` ≠ pin; sync still uses pin | FACT | documented |

Primary artefacts live in product repo:  
`https://github.com/MPunktBPunkt/ESP32.esp-iq` → `docs/PHASE1-BUILD-VALIDATION.md`, `docs/evidence/phase1/`.

## Rejected reopen attempts

Do not reopen without new lab evidence: continuous 80 MS/s host IQ; HTTP/SSE CAP16 bulk; RFMonitor hard hybrid; fake capture data as PASS.
