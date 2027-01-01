# A-2026-208 — BMW SAS / Security Access Service Complete Domain Audit

```yaml
id: bmw-sas-complete-2027-01
audit_id: A-2026-208
title: BMW Connected SAS — Etch API, registered-app handshake, F20 wire, transport scope
project_id: idrivelab
profile: desk-forensics
environment: mixed
started: 2027-01-01
ended: 2027-01-01
status: closed
standard_version: "0.7.2"
technologies:
  - bmw-sas-auth
  - bmw-etch-rpc
  - bmw-bcl
related_audits:
  - bmw-etch-service-inventory-2027-01
  - bmw-connected-sas-auth-2026-11-06
  - bmw-sas-auth-field-crypto-2026-11-21
  - f20-sas-wire-dec-2026-idrivelab-gap
  - mybmw-tunnel-sas-transport-2026-12
  - bmw-am-complete-2027-01
  - bmw-rhmi-complete-2027-01
local_upstream:
  idrive_connect_kit: pinned/BMWRemoting.sas.etch ← Kit @ 95492b06
  bmw_connected_analysis: /home/martin/projects/BMWConnectedAnalysis @ 9e96ac6
  aaidrive: /home/martin/projects/AAIdrive @ 252342d8
  idrivelab: /home/martin/projects/idrivelab @ 0ab74b0
note: >
  Protocol documentation for Etch SAS on an already-registered Connected-app path
  (certificate → challenge → login). No guidance for unauthorized access, key forgery,
  or bypass. Raw crypto bytes stay in field evidence trees, not in this audit.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Executive summary

**SAS** is the Etch **Security Access** surface on `BMWRemoting`: the phone presents a **public** PKCS#7 bundle, receives a **challenge**, returns a **signature** from the OEM security module, then uses RHMI/AM/CDS on the same session.

| Topic | Verdict | Evidence |
|-------|---------|----------|
| **Kit SAS symbols** | **5** methods, **0** events | [pinned/BMWRemoting.sas.etch](pinned/BMWRemoting.sas.etch) |
| **F20 wire (corpus)** | **2** measured (`sas_certificate`, `sas_login`) | [A-2026-202](../bmw-etch-service-inventory-2027-01/etch-api-matrix.json) |
| **F20 gaps** | **3** (`sas_crl`, `sas_permission`, `sas_logout`) | True gaps — Kit + IDL only; no OSS caller ([SAS-F20-EVIDENCE.md](SAS-F20-EVIDENCE.md)) |
| **Happy-path sequence** | cert → 16-B challenge → sign (OEM) → login → authorized Etch | Desk + field ([SAS-API.md](SAS-API.md)) |
| **mybmw-tunnel audit** | **Related, out of scope** | Transport/product path, not alternate SAS RPC set ([SAS-TRANSPORT-SCOPE.md](SAS-TRANSPORT-SCOPE.md)) |
| **Validator** | Portable (pin + inventory) | `python3 tools/validate_sas_matrix.py` |

### Consolidation map

| Directory | Role |
|-----------|------|
| [connected-sas-auth-2026-11-06](../bmw-connected-sas-auth-2026-11-06/README.md) | Desk reconstruction S1–S6, OSS sequence |
| [sas-auth-field-crypto-2026-11-21](../bmw-sas-auth-field-crypto-2026-11-21/README.md) | B3 field crypto closure (18/18 verify) |
| [f20-sas-wire-dec-2026](../f20-sas-wire-dec-2026-idrivelab-gap/README.md) | Dec 2026 F20 AAIdrive vs iDriveLab wire sizes |
| [mybmw-tunnel-sas-transport-2026-12](../mybmw-tunnel-sas-transport-2026-12/README.md) | **Tunnel vs RFCOMM** — not merged into SAS RPC matrix |

## Document index

| File | Content |
|------|---------|
| [SAS-API.md](SAS-API.md) | All 5 methods + handshake order |
| [sas-api-matrix.json](sas-api-matrix.json) | Machine matrix |
| [SAS-F20-EVIDENCE.md](SAS-F20-EVIDENCE.md) | F20 grades per symbol |
| [SAS-TRANSPORT-SCOPE.md](SAS-TRANSPORT-SCOPE.md) | Abgrenzung myBMW tunnel |
| [SAS-CONTRADICTIONS.md](SAS-CONTRADICTIONS.md) | Cross-audit disputes |
| [SAS-OPEN-QUESTIONS.md](SAS-OPEN-QUESTIONS.md) | P0/P1/P2 |
| [SAS-EXPERIMENTS.md](SAS-EXPERIMENTS.md) | Field gaps for crl/permission/logout |
| [tools/README.md](tools/README.md) | Build / validate |

## Regenerate

```bash
python3 audits/bmw-sas-complete-2027-01/tools/build_sas_api_matrix.py
python3 audits/bmw-sas-complete-2027-01/tools/validate_sas_matrix.py
```