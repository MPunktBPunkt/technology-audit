# A-2026-200 — BMW CDS complete capability matrix (Jan 2027)

```yaml
id: bmw-cds-complete-2027-01
audit_id: A-2026-200
title: BMW Car Data Service — full catalog, API, implementations, F20 evidence, Fahrerprofil
project_id: idrivelab
profile: desk-forensics
environment: mixed
started: 2027-01-01
ended: 2027-01-01
status: closed
standard_version: "0.7.2"
technologies:
  - bmw-cds
  - bmw-etch-rpc
  - bmw-bcl
  - bmw-rhmi
related_audits:
  - bmw-connected-analysis-coverage-2026-12
  - f20-idfrivelab-post-sas-cds-2026-12
  - bmw-cds-menu-path-field-2026-11-21
local_upstream:
  bmw_connected_analysis: /home/martin/projects/BMWConnectedAnalysis
  bmw_connected_analysis_commit: 9e96ac644c75e4949ebecc253e433d028efb4a91
  aaidrive: /home/martin/projects/AAIdrive
  aaidrive_commit: 252342d8fed9fea259bf6f11db36367e09064aa7
  gauge_app: /home/martin/projects/Gauge-App-for-NBTEvo-and-EntryNav2
  gauge_app_commit: 9e2357759ef872c4cb2ffbdfe1e541e4f84ecdbf
  idrivelab_catalog_commit: 0ab74b0a09921de710c0ce467524206ce7500632
note: >
  Evidence discipline: F20-MEASURED only with session id + RESPONSE in iDriveLab catalog matrix.
  SOURCE-DOCUMENTATION (BCA cds.md + Kit catalog) ≠ SOURCE-CODE (AAIdrive/iDriveLab) ≠ RHMI display path.
  No PKCS#7, no tunnel keys, no full capture blobs in this audit directory.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Executive summary

This audit connects **public CDS documentation**, **open-source implementations**, **iDriveLab wire decode + F20 probes**, **CarTelemetry / Fahrerprofil**, and **iDriveSim** field fixtures.

| Metric | Value | Evidence grade |
|--------|------:|----------------|
| Kit-derived property catalog | **264** | SOURCE-CODE + desk sync ([iDriveLab catalog](https://github.com/MPunktBPunkt/iDriveLab/blob/0ab74b0/docs/examples/cds-property-catalog.json)) |
| BCA `docs/cds.md` table rows (subset) | **~120+** named idents | SOURCE-DOCUMENTATION |
| F20 **wire RESPONSE** (merged lab matrix) | **181** | Hu returned JSON for ident (`measuredOutcome=RESPONSE`); includes ERROR/SENTINEL |
| F20 **VALUE** payload (`measuredClass`) | **110** | **F20-MEASURED** — trusted for data / Fahrerprofil use |
| F20 **ERROR** JSON on wire | **36** | `F20-ERROR-RESPONSE` (entitlement/restricted; not VALUE) |
| F20 **SENTINEL** / **EMPTY** | **33** + **2** | Wire placeholders; not business VALUE |
| Catalog slots still **OPEN** on F20 | **83** | UNKNOWN / not observed in probe session |
| AAIdrive `aaidriveCarInfoUi` properties | **44** | SOURCE-CODE |
| AAIdrive CarInfo UI string literals (grep) | **28** | SOURCE-CODE |
| Gauge App `CDS.md` overlap with catalog | **259** | SOURCE-DOCUMENTATION (F40 scan; not F20) |
| iDriveLab Etch CDS methods decoded | **read/subscribe only** | SOURCE-CODE; **no** `cds_setProperty*` usage |
| Kit Etch `cds_setProperty*` | **2 methods** | SOURCE-CODE; **F20-MEASURED write** = UNKNOWN |

**Central artefact:** [CDS-CAPABILITY-MATRIX.md](CDS-CAPABILITY-MATRIX.md) + machine-readable [cds-capability-matrix.json](cds-capability-matrix.json).

## Answer map (prompt §1–12)

1. **Public idents/properties** — full list in [CDS-PROPERTIES.md](CDS-PROPERTIES.md) (catalog pin); BCA narrative in upstream `docs/cds.md`.
2. **Read / subscription** — `cds_getPropertyAsync`, `cds_addPropertyChangedEventHandler`, callback `cds_onPropertyChangedEvent` ([CDS-API.md](CDS-API.md)).
3. **Events** — HU → app: `cds_onPropertyChangedEvent`; app registers per property + `intervalLimit`.
4. **Structures / units** — JSON per property; units in BCA table **Notes** column where present; matrix `Unit` = UNKNOWN unless copied from BCA row.
5. **AAIdrive** — [CDS-IMPLEMENTATIONS.md](CDS-IMPLEMENTATIONS.md) (`CDSConnection`, `CDSProperty`, Car Information flows).
6. **Other repos** — Gauge App (EntryNav2 CDS.md + C++ consumers).
7. **F20 measured** — [CDS-F20-EVIDENCE.md](CDS-F20-EVIDENCE.md) + [idrivelab-f20-measured-properties.json](idrivelab-f20-measured-properties.json).
8. **Desk-only** — 83 OPEN catalog names + properties with PLACEHOLDER/401 in early 31-name probe ([A-2026-189](../f20-idfrivelab-post-sas-cds-2026-12/README.md)).
9. **CarTelemetry** — mapping table in [CDS-CAPABILITY-MATRIX.md](CDS-CAPABILITY-MATRIX.md#cartelemetry--cds).
10. **Fahrerprofil gaps** — `driving.speedDisplayed` not F20-measured; instant consumption UI partly synthetic; see Fahrerprofil section.
11. **Write / command** — Kit documents `cds_setPropertyAsync` / `cds_setPropertyBinaryAsync`; BCA cds page omits; AAIdrive/iDriveLab **NOT_FOUND**; bt-analyzer B3 capture shows wire **calls exist** on some stacks — **F20 iDriveLab path not proven**.
12. **Grades** — per-cell tags in capability matrix; never promote SOURCE-CODE to F20-MEASURED.

## Stack separation (CDS vs RHMI)

```text
F20 sensors / buses
      ↓
CDS (cds_* Etch)
      ↓
CarTelemetry / VehicleDataSnapshot
      ↓
iDrive Basic Fahrerprofil + RHMI setData (models)
      ↓
HU display
```

RHMI does **not** originate vehicle speed; it only renders models fed by the app.

## Abschluss-Evidence (Fahrerprofil core)

| Signal | DOCUMENTED | AAIdrive | F20 | BASIC UI | SIM |
|--------|:---:|:---:|:---:|:---:|:---:|
| `driving.speedActual` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `engine.RPMSpeed` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `driving.gear` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `sensors.fuel` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `driving.averageConsumption` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `engine.temperature` | ✓ | ✓ | ✓ | ✓ (extended) | ✓ |
| `driving.acceleration` | ✓ | partial | ✓ | ✓ (G-meter) | ✓ |
| `navigation.GPSPosition` | ✓ | ✓ | ✓ | ✓ (diag) | ✓ |
| `engine.torque` | ✓ | partial | ✓ | ✓ (diag) | ✓ |
| `driving.averageSpeed` | ✓ | ✓ | ✓ | planned | ✓ |
| `driving.mode` | ✓ | partial | ✓ | planned | ✓ |
| `driving.speedDisplayed` | ✓ | partial | **✗** | mapped | ✓ (synthetic) |

## P0 / P1 / P2 field tests

| Pri | Test |
|-----|------|
| **P0** | `driving.speedDisplayed` — subscribe + drive; confirm RESPONSE vs OPEN in catalog matrix |
| **P0** | Repeat **167/264** one-shot sweep after HU firmware / SAS policy change (regression guard) |
| **P1** | `navigation.GPSExtendedInfo` / `navigation.currentPositionDetailedInfo` — classify 401 vs VALUE on F20 |
| **P1** | `cds_setPropertyAsync` — controlled write on non-iDriveLab app (e.g. AAIdrive path) with wire log; **do not** assume iDriveLab safety |
| **P2** | Entertainment / climate CDS vast OPEN set — sample 10 restricted idents for ENTitlement pattern |

## Document index

| File | Purpose |
|------|---------|
| [CDS-API.md](CDS-API.md) | Etch method matrix |
| [CDS-PROPERTIES.md](CDS-PROPERTIES.md) | Catalog + domains |
| [CDS-F20-EVIDENCE.md](CDS-F20-EVIDENCE.md) | Sessions + classes |
| [CDS-IMPLEMENTATIONS.md](CDS-IMPLEMENTATIONS.md) | AAIdrive, Gauge, iDriveLab |
| [CDS-CAPABILITY-MATRIX.md](CDS-CAPABILITY-MATRIX.md) | Cross-layer matrix |
| [CDS-SOURCES.md](CDS-SOURCES.md) | Repos + commits |

Regenerate matrix: `python3 audits/bmw-cds-complete-2027-01/tools/generate_cds_capability_matrix.py` then `validate_cds_capability_matrix.py`. Generator notes: [tools/README.md](tools/README.md).

## Exit-Kriterien

| # | Kriterium | Status |
|---|-----------|--------|
| 1 | BMWConnectedAnalysis lokal @ pinned commit analysiert | met |
| 2 | CDS-Dokumentation / Katalog 264 Properties erfasst | met |
| 3 | CDS-API vollständig (Kit + BCA delta) | met |
| 4 | AAIdrive CDS-Verwendung analysiert | met |
| 5 | Weitere öffentliche Implementierung (Gauge App) | met |
| 6 | iDriveLab + CarTelemetry gemappt | met |
| 7 | F20-Captures → Properties (181 wire RESPONSE; 110 VALUE) | met |
| 8 | F20-MEASURED vs Desk strikt getrennt | met |
| 9 | Read vs Subscribe dokumentiert | met |
| 10 | CDS Write explizit untersucht | met |
| 11 | Fahrerprofil-Matrix | met |
| 12 | iDriveSim CDS-Ident-Katalog abgeglichen | met |
| 13 | Quellen + Commits in CDS-SOURCES.md | met |
| 14 | `ta-assist index` (Audit registriert) | met |
| 15 | P0/P1/P2 Feldtestplan | met |
| 16 | CDS-Schreiben F20 iDriveLab | open (C-CDS-COMPLETE-006) |

## Lessons

- Kit Etch enthält **Schreib-**CDS-Methoden, die in BCA `cds.md` fehlen; Write-Evidenz nicht aus Dokumentationslücken schließen.
- **181/264 wire RESPONSE** ≠ **110 VALUE**: ERROR-Zeilen (z. B. `api.carcloud`, Cabrio-/Sitz-Properties am 118d) sind Draht-Nachweis der Ablehnung, keine Fahrzeugdaten — Matrix-Feld `f20` ab Generator-Fix.
- **110/264 VALUE** ersetzt nicht „alle Properties am F20 subscribbar“ — OPEN bleibt **UNKNOWN**, nicht „existiert nicht“.
- `driving.speedDisplayed` ist das einzige Fahrerprofil-CDS-Feld mit Snapshot-Mapping aber ohne F20-Matrix-Nachweis — priorisierter Feldtest.