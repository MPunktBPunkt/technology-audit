# Evidence — A-2026-208

| ID | File / source | Description |
|----|---------------|-------------|
| EVID-SAS-API-MATRIX | [sas-api-matrix.json](sas-api-matrix.json) | 5 rows; `f20_measured_count=2` |
| EVID-SAS-F20 | [SAS-F20-EVIDENCE.md](SAS-F20-EVIDENCE.md) | Per-symbol F20 grades |
| EVID-SAS-ETCH-PIN | [pinned/BMWRemoting.sas.etch](pinned/BMWRemoting.sas.etch) | Portable Kit excerpt @ `95492b06` |
| EVID-SAS-INVENTORY | [A-2026-202 etch-service-inventory.json](../bmw-etch-service-inventory-2027-01/etch-service-inventory.json) SAS block | F20 methodEvidence |
| EVID-SAS-DESK-SEQ | [connected-sas-auth AUDIT-REPORT](../bmw-connected-sas-auth-2026-11-06/AUDIT-REPORT.md) §6–7 | Desk sequence |
| EVID-SAS-FIELD-CRYPTO | [field-crypto README](../bmw-sas-auth-field-crypto-2026-11-21/README.md) | B3 verify 18/18 (external raw tree) |
| EVID-SAS-F20-186 | [f20-sas-wire-gap](../f20-sas-wire-dec-2026-idrivelab-gap/README.md) | Dec 2026 sizes / ACCEPT |
| EVID-SAS-TUNNEL-SCOPE | [mybmw-tunnel A-2026-187](../mybmw-tunnel-sas-transport-2026-12/README.md) | Transport scope only |
| EVID-SAS-OSS-GAP | Repo grep AAIdrive + idrivelab `.kt` for `sas_crl` / `sas_permission` / `sas_logout` | **No callers** (2027-01-01) |

No PKCS#7 payloads or private key material committed in this directory.