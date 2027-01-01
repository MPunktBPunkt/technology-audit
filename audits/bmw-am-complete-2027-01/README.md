# A-2026-201 — BMW AM / Application Management Complete Audit

```yaml
id: bmw-am-complete-2027-01
audit_id: A-2026-201
title: BMW Connected Application Manager — API, lifecycle, menu, RHMI coupling, F20 wire
project_id: idrivelab
profile: desk-forensics
environment: mixed
started: 2027-01-01
ended: 2027-01-01
status: closed
standard_version: "0.7.2"
technologies:
  - bmw-etch-rpc
  - bmw-bcl
  - bmw-rhmi
  - bmw-sas-auth
related_audits:
  - bmw-am-bootstrap-field-2026-11-21
  - f20-idfrivelab-post-sas-cds-2026-12
  - f20-sas-wire-dec-2026-idrivelab-gap
  - mybmw-tunnel-sas-transport-2026-12
  - bmw-rhmi-imagedata-wire-2026-12
  - f20-rhmi-deep-audit-2026-12
  - idriveconnectaddons-screenmirror-desk-2026-12
  - bmw-cds-complete-2027-01
  - bmw-connected-analysis-coverage-2026-12
local_upstream:
  bmw_connected_analysis: /home/martin/projects/BMWConnectedAnalysis @ 9e96ac644c75e4949ebecc253e433d028efb4a91
  aaidrive: /home/martin/projects/AAIdrive @ 252342d8fed9fea259bf6f11db36367e09064aa7
  idrive_connect_kit: /home/martin/projects/IDriveConnectKit @ desk
  idrive_connect_addons: /home/martin/projects/IDriveConnectAddons @ 270032dac044140aafd59ad91723040bd326b232
  idrivelab: /home/martin/projects/idrivelab @ 0ab74b0a09921de710c0ce467524206ce7500632
note: >
  AM = Connected Apps menu placeholder + launch events. Not CDS, not RHMI UI, not SAS crypto.
  am_sync is AAIdrive diagnostics only (REJECTED as Etch). No secrets in this audit tree.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Executive summary

**AM (Application Manager)** is the Etch surface for **registering Connected Drive menu tiles**, receiving **user launch** callbacks, and optional **loading-hint** RPCs while a full **RHMI** app spins up.

| Topic | Verdict | Evidence |
|-------|---------|----------|
| **Kit AM symbols** | **9** (8 App→HU + `am_onAppEvent`) | SOURCE-CODE ([am-api-matrix.json](am-api-matrix.json)) |
| **BCA documentation** | create → handler → register → event flow | SOURCE-DOCUMENTATION |
| **F20 wire (corpus)** | **6** method names observed | F20-MEASURED ([idrivelab-f20-am-measured.json](idrivelab-f20-am-measured.json)) |
| **iDriveLab F20 menu** | `am_registerApp` for `lab.idrive.basic` / console | F20-MEASURED + HUMAN-OBSERVED ([A-2026-189](../f20-idfrivelab-post-sas-cds-2026-12/README.md)) |
| **`am_sync`** | **Not** an Etch method | REJECTED — AAIdrive `LabMusicDiagnostics.logAmSync` |
| **AM handle = RHMI handle** | **No** | REJECTED (F20: AM 1/10/12 vs RHMI 24/26) |
| **Menu visibility** | `am_registerApp` map drives tile | F20-MEASURED + SOURCE-DOCUMENTATION |
| **Launch chain** | `am_onAppEvent` → app opens RHMI | SOURCE-CODE + partial F20 |
| **Second entry for `lab.idrive.basic`** | Vollbild design (same `appId`) | **UNKNOWN** — requires EXP-AM-SECOND-ENTRY |
| **Screen Mirror** | Separate `appId`, own AM+RHMI session | SOURCE-CODE; AM wire intermittent in captures |

### Architecture (evidence-graded)

```text
Android app                    Etch / BCL              HU
───────────                    ──────────              ──
sas_login (SAS)        ─────────────────────────────► authorized
am_create              ─────────────────────────────► AM handle (int)
am_addAppEventHandler  ─────────────────────────────►
am_registerApp         ─────────────────────────────► Connected menu tile
        │                                              │
        │         am_onAppEvent (AM_APP_START)  ◄──────┘ user tap
        ▼
rhmi_create / initialize ───────────────────────────► RHMI session (separate handle)
```

CDS `hmi.graphicalContext` runs **in parallel** for HU UI context — see [AM-MENU.md](AM-MENU.md).

## Document index

| File | Content |
|------|---------|
| [AM-API.md](AM-API.md) | Full method matrix |
| [AM-LIFECYCLE.md](AM-LIFECYCLE.md) | State machine + grades |
| [AM-EVENTS.md](AM-EVENTS.md) | `AMEvent` / callbacks |
| [AM-IDENTITY.md](AM-IDENTITY.md) | appId / package / SAS |
| [AM-MENU.md](AM-MENU.md) | Menu map + CDS context |
| [AM-RHMI-RELATION.md](AM-RHMI-RELATION.md) | Separation table |
| [AM-F20-EVIDENCE.md](AM-F20-EVIDENCE.md) | Wire matrix |
| [AM-IMPLEMENTATIONS.md](AM-IMPLEMENTATIONS.md) | AAIdrive / iDriveLab / Addons |
| [AM-CAPABILITY-MATRIX.md](AM-CAPABILITY-MATRIX.md) | Cross-layer summary |
| [AM-SOURCES.md](AM-SOURCES.md) | Pins |
| [AM-OPEN-QUESTIONS.md](AM-OPEN-QUESTIONS.md) | P0/P1/P2 |
| [AM-EXPERIMENTS.md](AM-EXPERIMENTS.md) | Field plans |

Machine-readable: [am-api-matrix.json](am-api-matrix.json), [am-capability-matrix.json](am-capability-matrix.json).

## Exit-Kriterien

| # | Kriterium | Status |
|---|-----------|--------|
| 1 | Kit + BCA AM API captured | met |
| 2 | Lifecycle model with per-edge evidence | met |
| 3 | AAIdrive + iDriveLab + Screen Mirror source map | met |
| 4 | F20 wire harvest (`idrivelab-f20-am-measured.json`) | met |
| 5 | AM ↔ RHMI ↔ CDS separation tables | met |
| 6 | Screen Mirror chapter (AM vs RHMI vs MediaProjection) | met |
| 7 | Multiple session / second entry assessed | met (mostly UNKNOWN) |
| 8 | `am_sync` Etch hypothesis tested | met (REJECTED) |
| 9 | P0 experiments documented | met |
| 10 | Cross-links A-2026-186…200 | met |

## Lessons

- Treat **`am_sync` journal lines** as AAIdrive music diagnostics, not protocol documentation.
- **Multiple `am_create` handles** on one phone session are normal (AAIdrive modules); do not merge with RHMI handle namespaces.
- Captures often **start after SAS** — absence of `am_create` in a window ≠ skipped on vehicle.