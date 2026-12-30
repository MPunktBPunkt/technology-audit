# A-2026-196 — BMWConnectedAnalysis full coverage & command inventory (Dec 2026)

```yaml
id: bmw-connected-analysis-coverage-2026-12
audit_id: A-2026-196
title: BMWConnectedAnalysis local snapshot, command inventory, and technology-audit coverage matrix
project_id: idrivelab
profile: desk-forensics
started: 2026-12-29
ended: 2026-12-29
status: closed
environment: desk
standard_version: "0.7.2"
technologies:
  - bmw-rhmi
  - bmw-etch-rpc
  - bmw-sas-auth
  - bmw-cds
  - bmw-bcl
  - bmw-av-session
related_audits:
  - bmw-rhmi-connected-analysis-desk-2026-12
  - bmw-rhmi-id5-events-entic-desk-2026-12
  - bmw-rhmi-imagedata-wire-2026-12
  - aaidrive-audio-transport-forensics-2026-12
  - aaidrive-audio-source-av-context-2026-12
  - f20-idfrivelab-post-sas-cds-2026-12
local_upstream_clone: /home/martin/projects/BMWConnectedAnalysis
upstream_commit: 9e96ac644c75e4949ebecc253e433d028efb4a91
note: >
  Evidenz: SOURCE-DOCUMENTATION-FACT (BMWConnectedAnalysis), SOURCE-CODE-FACT (IDriveConnectKit Etch).
  F20-MEASURED only where cited from prior field audits — never inferred from docs alone.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

**30.12.2026 sync:** [A-2026-197](../f20-aaidrive-cross-capture-sync-2026-12/README.md) · [technology-audit-sync-20261230.md](../../docs/lab-results/technology-audit-sync-20261230.md)

---

## Executive summary

This audit is the **coverage layer** between [BMWConnectedAnalysis](https://bimmergestalt.github.io/BMWConnectedAnalysis/), our **technology-audit** campaigns, **AAIdrive / IDriveConnectKit** source, and **F20** measurements.

| Metric | Count | Definition |
|--------|------:|------------|
| BCA documentation pages inventoried | **16** | All `docs/*.md` in upstream `main@9e96ac6` |
| AIDL files | **1** | Reconstructed `ICarSecurityService` |
| Etch commands / callbacks catalogued | **68** | Parsed from `IDriveConnectKit` `BMWRemoting.etch` + doc-only names |
| Received HMI event IDs (documented table) | **19** | `rhmi-events.md` |
| Event / action parameter IDs | **37** | `rhmi-events.md` |
| RHMI component property IDs | **47** | `rhmi-resources.md` |
| Description action / trigger event types | **10** | XML + flows in BCA |
| Known Apps rows (BCA page) | **30+** | See [APP-INVENTORY.md](APP-INVENTORY.md) |
| Related technology audits (BMW Connected scope) | **12** | See [COVERAGE-MATRIX.md](COVERAGE-MATRIX.md) |
| BCA pages with **full** Etch command semantics in BCA alone | **~6** | RHMI, CDS, AV, Map, Auth, BCL — remainder is narrative |
| F20 **MEASURED** protocol claims (via prior audits / lab-results) | **partial** | SAS, CDS subscribe, RHMI READY, State-24 shell — not full command grid |

**Coverage %:** Not quoted — the normative Etch surface (68 symbols) is only **partly** described in BMWConnectedAnalysis; completeness is measured as **inventory captured**, not “HU validated”.

**Central artefact:** [command-inventory.yaml](command-inventory.yaml) (machine-readable). Regenerate: `python3 tools/bmw_connected_analysis_inventory.py`.

**iDriveLab digest:** [RHMI-PROTOCOL-REFERENCES.md](https://github.com/MPunktBPunkt/iDriveLab/blob/main/docs/basic/RHMI-PROTOCOL-REFERENCES.md) · missions: [RESEARCH-MISSIONS.md](RESEARCH-MISSIONS.md).

### Evidence rule (unchanged)

`DOCUMENTATION ≠ SOURCE CODE ≠ WIRE ≠ F20 VISIBLE`

---

## Audit index

| Document | Purpose |
|----------|---------|
| [SCOPE.md](SCOPE.md) | Boundaries, non-goals |
| [SOURCE-SNAPSHOT.md](SOURCE-SNAPSHOT.md) | Upstream pin + local paths |
| [LOCAL-SOURCES.md](LOCAL-SOURCES.md) | Research dependency pins |
| [DOCUMENTATION-INVENTORY.md](DOCUMENTATION-INVENTORY.md) | All BCA pages → protocol areas |
| [COMMAND-INVENTORY.md](COMMAND-INVENTORY.md) | Etch / BCL / AIDL commands |
| [EVENT-INVENTORY.md](EVENT-INVENTORY.md) | HMI + trigger events |
| [ACTION-INVENTORY.md](ACTION-INVENTORY.md) | DESCRIPTION actions |
| [MODEL-INVENTORY.md](MODEL-INVENTORY.md) | Model types |
| [PROPERTY-INVENTORY.md](PROPERTY-INVENTORY.md) | Property IDs |
| [APP-INVENTORY.md](APP-INVENTORY.md) | Known Apps / basecores |
| [COVERAGE-MATRIX.md](COVERAGE-MATRIX.md) | BCA topic ↔ existing audits |
| [F20-EVIDENCE-MATRIX.md](F20-EVIDENCE-MATRIX.md) | Per-domain F20 status |
| [GAPS.md](GAPS.md) | Open research |
| [RESEARCH-MISSIONS.md](RESEARCH-MISSIONS.md) | Prioritized missions |