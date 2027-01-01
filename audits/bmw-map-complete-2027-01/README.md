# A-2026-205 — BMW MAP / Navigation overlay Etch domain (Jan 2027)

```yaml
id: bmw-map-complete-2027-01
audit_id: A-2026-205
title: BMWRemoting map_* — KMZ import, overlay, and map_onEvent lifecycle
project_id: idrivelab
profile: desk-forensics
environment: desk
started: 2027-01-01
ended: 2027-01-01
status: closed
standard_version: "0.7.2"
technologies:
  - bmw-etch-rpc
  - bmw-bcl
  - bmw-rhmi
related_audits:
  - bmw-etch-service-inventory-2027-01
  - bmw-connected-analysis-coverage-2026-12
note: >
  Largest unaudited Etch prefix (12/66 symbols). No AAIdrive/iDriveLab callers.
  Knowledge-base completeness; iDriveLab/PiDrive navigation not planned — field tests P2/nice-to-have.
```

Evidence: [evidence.md](evidence.md).

## Symbol completeness (Teil 0)

Kit `BMWRemoting.etch` lines 241–255: **11** `map_*` methods + **1** callback `map_onEvent` = **12** symbols. Enums `MapEvent`, `MapMode` in same file. No additional `map_*` in Kit @ `95492b06`. Matches A-2026-202 MAP service. **66** total symbols unchanged.

## Purpose (SOURCE-DOCUMENTATION-FACT)

Per **BCA** [rhmi-map.md](https://github.com/MPunktBPunkt/BMWConnectedAnalysis/blob/main/docs/rhmi-map.md): third-party Connected apps import **KMZ/KML** points-of-interest to the HU map, show/hide overlays, highlight locations, and react to `map_onEvent` during chunked import. RHMI map **UI** drives user selection; `map_highlight` ties to placemarks.

## iDriveLab relevance

**SOURCE-DOCUMENTATION-FACT / project scope:** No navigation/map overlay feature in iDriveLab or PiDrive roadmap at audit time. Audit is **protocol inventory**, not a delivery commitment. P0 field tests downgraded to **P2 (nice-to-have)** unless product scope changes.

## Summary

| Metric | Value |
|--------|------:|
| Symbols | **12** |
| F20-MEASURED | **0** / 12 |
| AAIdrive | **no** `map_*` Etch (Mapbox flavor is separate) |
| iDriveLab | **no** callers |
| Primary sources | Kit + BCA only |

## Artifacts

[MAP-API.md](MAP-API.md) · [MAP-LIFECYCLE.md](MAP-LIFECYCLE.md) · [map-api-matrix.json](map-api-matrix.json) · [MAP-F20-EVIDENCE.md](MAP-F20-EVIDENCE.md) · [MAP-OPEN-QUESTIONS.md](MAP-OPEN-QUESTIONS.md)

`python3 tools/validate_map_matrix.py`