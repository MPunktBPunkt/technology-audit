# A-2026-207 — BMW RHMI / Remote HMI Complete Domain Audit

```yaml
id: bmw-rhmi-complete-2027-01
audit_id: A-2026-207
title: BMW Connected RHMI — Etch API, F20 wire, model/property semantics, cross-audit consolidation
project_id: idrivelab
profile: desk-forensics
environment: mixed
started: 2027-01-01
ended: 2027-01-01
status: closed
standard_version: "0.7.2"
technologies:
  - bmw-etch-rpc
  - bmw-rhmi
  - bmw-bcl
  - bmw-sas-auth
related_audits:
  - bmw-etch-service-inventory-2027-01
  - bmw-am-complete-2027-01
  - bmw-cds-complete-2027-01
  - bmw-rhmi-connected-analysis-desk-2026-12
  - bmw-rhmi-id5-events-entic-desk-2026-12
  - bmw-rhmi-id5-post-ready-f20-2026-12
  - bmw-rhmi-imagedata-wire-2026-12
  - bmw-rhmi-music-handle23-field-2026-11-21
  - bmw-rhmi-resource-package-differential-2026-12
  - f20-rhmi-deep-audit-2026-12
local_upstream:
  idrive_connect_kit: /home/martin/projects/IDriveConnectKit/idriveconnectkit-etch/BMWRemoting.etch @ 95492b06
  bmw_connected_analysis: /home/martin/projects/BMWConnectedAnalysis @ 9e96ac644c75e4949ebecc253e433d028efb4a91
  aaidrive: /home/martin/projects/AAIdrive @ 252342d8fed9fea259bf6f11db36367e09064aa7
  idrivelab: /home/martin/projects/idrivelab @ 0ab74b0a09921de710c0ce467524206ce7500632
note: >
  Consolidates six RHMI partial audits (Dec 2026) into one domain entry with matrix +
  validator. Raw findings remain in source audit directories. No PKCS#7 / secrets in tree.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Executive summary

**RHMI** is the Etch surface for Connected-app HMI sessions: resource upload, model updates (`rhmi_setData`), component properties, HU callbacks, and lifecycle RPCs.

| Topic | Verdict | Evidence |
|-------|---------|----------|
| **Kit RHMI symbols** | **19** (17 methods + 2 events) | SOURCE-CODE @ `95492b06` ([rhmi-api-matrix.json](rhmi-api-matrix.json)) |
| **F20 wire (corpus)** | **13** symbols observed | F20-MEASURED ([A-2026-202](../bmw-etch-service-inventory-2027-01/etch-api-matrix.json)) |
| **F20 gaps** | **6** symbols not in jsonl harvest | F20-NOT-CAPTURED ([RHMI-F20-EVIDENCE.md](RHMI-F20-EVIDENCE.md)) |
| **`rhmi_setDataImageId`** | **Not** an Etch RPC | REJECTED — Kit uses `rhmi_setData` via `RHMIApplicationEtch.setModel` for `imageIdModel` |
| **`rhmi_setResourceCached`** | Kit helper, not Etch | See [A-2026-202 DISCREPANCIES](../bmw-etch-service-inventory-2027-01/DISCREPANCIES.md) |
| **Cover model 456** | `raImageModel` + IMAGEDATA on wire | F20-MEASURED ([imagedata-wire](../bmw-rhmi-imagedata-wire-2026-12/README.md)) |
| **Toolbar `imageIdModel` 443 / 465–475** | Int / `RHMIResourceIdentifier` only | SOURCE-CODE + desk XML ([iDriveLab CHANGELOG](https://github.com/MPunktBPunkt/iDriveLab/blob/main/docs/basic/CHANGELOG.md)) |
| **Cross-audit contradictions** | Domain table | [RHMI-CONTRADICTIONS.md](RHMI-CONTRADICTIONS.md) |
| **Validator** | `method_count == 19` | `python3 tools/validate_rhmi_matrix.py` |

### Consolidation map (source audits — not deleted)

| Directory | Role |
|-----------|------|
| [connected-analysis-desk-2026-12](../bmw-rhmi-connected-analysis-desk-2026-12/README.md) | BCA property / ACK / setData semantics |
| [id5-events-entic-desk-2026-12](../bmw-rhmi-id5-events-entic-desk-2026-12/README.md) | Event / model binding desk |
| [id5-post-ready-f20-2026-12](../bmw-rhmi-id5-post-ready-f20-2026-12/README.md) | State 23/24 shell + toolbar wire |
| [imagedata-wire-2026-12](../bmw-rhmi-imagedata-wire-2026-12/README.md) | IMAGEDATA payloads F20 |
| [music-handle23-field-2026-11-21](../bmw-rhmi-music-handle23-field-2026-11-21/README.md) | B3 handle 23 catalog |
| [resource-package-differential-2026-12](../bmw-rhmi-resource-package-differential-2026-12/README.md) | checkResource / asset differential |
| [f20-rhmi-deep-audit-2026-12](../f20-rhmi-deep-audit-2026-12/README.md) | Prior full-session inventory (superseded as **entry** by this audit) |

## Document index

| File | Content |
|------|---------|
| [RHMI-API.md](RHMI-API.md) | All 19 symbols: signature, direction, parameters, return |
| [rhmi-api-matrix.json](rhmi-api-matrix.json) | Machine matrix + F20 flags |
| [RHMI-F20-EVIDENCE.md](RHMI-F20-EVIDENCE.md) | Per-symbol F20 grade + capture refs |
| [RHMI-ALT-AUDIT-COVERAGE.md](RHMI-ALT-AUDIT-COVERAGE.md) | Which partial audit covers which measured symbol |
| [RHMI-PROPERTIES.md](RHMI-PROPERTIES.md) | Property ID catalog with evidence grade |
| [RHMI-CONTRADICTIONS.md](RHMI-CONTRADICTIONS.md) | Cross-audit disputes (not duplicating closed altaudit rows) |
| [RHMI-OPEN-QUESTIONS.md](RHMI-OPEN-QUESTIONS.md) | P0/P1/P2 backlog |
| [RHMI-EXPERIMENTS.md](RHMI-EXPERIMENTS.md) | Field mini-experiments for the six wire gaps |

## Regenerate matrix

```bash
python3 audits/bmw-rhmi-complete-2027-01/tools/build_rhmi_api_matrix.py
python3 audits/bmw-rhmi-complete-2027-01/tools/validate_rhmi_matrix.py
```

Validator is **repo-portable**: signatures come from [pinned/BMWRemoting.rhmi.etch](pinned/BMWRemoting.rhmi.etch); inventory from [A-2026-202](../bmw-etch-service-inventory-2027-01/etch-service-inventory.json). See [tools/README.md](tools/README.md).