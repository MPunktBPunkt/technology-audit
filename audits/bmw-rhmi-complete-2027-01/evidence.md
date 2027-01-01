# Evidence — A-2026-207

## Artifacts in this directory

| ID | File | Description |
|----|------|-------------|
| EVID-RHMI-API-MATRIX | [rhmi-api-matrix.json](rhmi-api-matrix.json) | 19-row API matrix; `f20_measured_count=13` |
| EVID-RHMI-API-MD | [RHMI-API.md](RHMI-API.md) | Human API reference |
| EVID-RHMI-F20 | [RHMI-F20-EVIDENCE.md](RHMI-F20-EVIDENCE.md) | Per-symbol F20 grades |
| EVID-RHMI-ALT-COVERAGE | [RHMI-ALT-AUDIT-COVERAGE.md](RHMI-ALT-AUDIT-COVERAGE.md) | Six partial audits × 13 measured symbols |
| EVID-RHMI-PROPERTIES | [RHMI-PROPERTIES.md](RHMI-PROPERTIES.md) | Property ID catalog |
| EVID-RHMI-CONTRA | [RHMI-CONTRADICTIONS.md](RHMI-CONTRADICTIONS.md) | Cross-audit disputes |
| EVID-RHMI-INVENTORY | [A-2026-202 etch-service-inventory.json](../bmw-etch-service-inventory-2027-01/etch-service-inventory.json) RHMI block | Authoritative F20 method list |
| EVID-RHMI-ETCH | Kit `BMWRemoting.etch` @ `95492b06` | 17 methods + 2 events |
| EVID-RHMI-ETCH-PIN | [pinned/BMWRemoting.rhmi.etch](pinned/BMWRemoting.rhmi.etch) | Portable validator signature pin |
| EVID-RHMI-SETMODEL | Kit `RHMIApplicationEtch.kt` `setModel` | `rhmi_setData` for imageId models |
| EVID-RHMI-NO-SETDATAIMAGEID | Repo grep Kit + idrivelab + technology-audit | Zero matches `rhmi_setDataImageId` |
| EVID-IL-456-F20 | [imagedata-wire](../bmw-rhmi-imagedata-wire-2026-12/evidence.md) | Cover 456 IMAGEDATA |
| EVID-IL-443-CLASS | iDriveLab `Id5RaImageSlot.kt`, `ID5-MIRROR-LAB-PROFILE-CONCEPT.md` @ `0ab74b0` | 443 imageIdModel |

## Upstream pins

See [README.md](README.md) `local_upstream`.

## Regenerate

```bash
python3 audits/bmw-rhmi-complete-2027-01/tools/build_rhmi_api_matrix.py
python3 audits/bmw-rhmi-complete-2027-01/tools/validate_rhmi_matrix.py
```