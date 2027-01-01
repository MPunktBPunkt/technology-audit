# A-2026-206 — BMW VER / Protocol version Etch domain (Jan 2027)

```yaml
id: bmw-ver-complete-2027-01
audit_id: A-2026-206
title: BMWRemoting ver_getVersion — keepalive and handshake ordering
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
related_audits:
  - bmw-etch-service-inventory-2027-01
  - bmw-info-complete-2027-01
source_pins:
  idrive_connect_kit: 95492b06d43c06c7b7f322001c4dc636c2cecf28
  aaidrive: 252342d8fed9fea259bf6f11db36367e09064aa7
  idrivelab: 0ab74b0a09921de710c0ce467524206ce7500632
```

Evidence: [evidence.md](evidence.md).

## Symbol completeness (Teil 0)

Kit `BMWRemoting.etch` line 139: **only** `VersionInfo ver_getVersion()`. No `ver_*` events. Matches A-2026-202 VER service (**1** method). **66** symbols total unchanged.

## Summary

| Metric | Value |
|--------|------:|
| Symbols | **1** |
| F20-MEASURED | **1** / 1 |
| Observed return (F20 AAIdrive sessions) | `VersionInfo(major=5; minor=3; revision=0)` |
| Desk sim (7T mirror) | major **4** — different profile, not F20 field |

**Role:** Lightweight RPC probe / keepalive (AAIdrive `CarProber`; iDriveLab docs ~5 s interval). Not a substitute for SAS authentication.

## Artifacts

[VER-API.md](VER-API.md) · [ver-api-matrix.json](ver-api-matrix.json) · [VER-F20-EVIDENCE.md](VER-F20-EVIDENCE.md) · [VER-OPEN-QUESTIONS.md](VER-OPEN-QUESTIONS.md)

`python3 tools/validate_ver_matrix.py`