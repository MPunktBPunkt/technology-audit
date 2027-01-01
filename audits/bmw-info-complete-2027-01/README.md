# A-2026-204 — BMW INFO / System info Etch domain (Jan 2027)

```yaml
id: bmw-info-complete-2027-01
audit_id: A-2026-204
title: BMWRemoting info_* — getSystemInfo contract and evidence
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
related_audits:
  - bmw-etch-service-inventory-2027-01
  - bmw-ver-complete-2027-01
source_pins:
  idrive_connect_kit: 95492b06d43c06c7b7f322001c4dc636c2cecf28
  idrivelab: 0ab74b0a09921de710c0ce467524206ce7500632
note: >
  Single INFO symbol on BMWRemoting. No F20 wire in corpus. iDriveLab lists RPC name in decoder only — not a product call path.
```

Evidence: [evidence.md](evidence.md).

## Symbol completeness (Teil 0)

Verified against `IDriveConnectKit/idriveconnectkit-etch/BMWRemoting.etch` lines 138–139: **exactly one** `info_*` symbol — `Map info_getSystemInfo(string component)`. No `info_*` events. Matches [A-2026-202](../bmw-etch-service-inventory-2027-01/etch-service-inventory.json) INFO service (**1** method, **0** events). **66** total Etch symbols unchanged.

## Purpose

Etch **INFO** returns a generic `Map` keyed by HU “component” string. It is **not** the BCA “CarAPI” Intent discovery protocol ([carapi.md](https://github.com/MPunktBPunkt/BMWConnectedAnalysis/blob/main/docs/carapi.md) — separate mechanism).

## Summary

| Metric | Value |
|--------|------:|
| Kit symbols | **1** |
| F20-MEASURED | **0** / 1 |
| AAIdrive usage | **none** (grep) |
| iDriveLab usage | **decoder name list only** (`protocol/etch/Etch.kt`) — no `info_getSystemInfo` call site |
| BCA Etch doc | **none** for this RPC |

**Core finding:** Documented API surface is minimal; payload semantics for `component` and map keys are **UNKNOWN** without field capture or OEM source beyond Kit IDL.

## Artifacts

| File | Role |
|------|------|
| [INFO-API.md](INFO-API.md) | Signatures + grades |
| [info-api-matrix.json](info-api-matrix.json) | Machine matrix |
| [INFO-F20-EVIDENCE.md](INFO-F20-EVIDENCE.md) | Wire grades |
| [INFO-OPEN-QUESTIONS.md](INFO-OPEN-QUESTIONS.md) | Field tests |

Validator: `python3 tools/validate_info_matrix.py`