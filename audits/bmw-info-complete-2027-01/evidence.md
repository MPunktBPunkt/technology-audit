# Evidence — A-2026-204 INFO

| ID | Grade | Pointer |
|----|-------|---------|
| EVID-INFO-ETCH-KIT | SOURCE-CODE-FACT | `IDriveConnectKit/.../BMWRemoting.etch` L138 `info_getSystemInfo` @ `95492b06` |
| EVID-INFO-INVENTORY | SOURCE-DOCUMENTATION-FACT | [A-2026-202 etch-service-inventory.json](../bmw-etch-service-inventory-2027-01/etch-service-inventory.json) INFO block |
| EVID-INFO-AAI-ABSENT | SOURCE-CODE-FACT | No `info_getSystemInfo` in AAIdrive @ `252342d8` |
| EVID-INFO-IL-DECODER | SOURCE-CODE-FACT | iDriveLab `protocol/etch/Etch.kt` symbol list @ `0ab74b0` — not a call path |
| EVID-INFO-F20-ABSENT | F20-NOT-CAPTURED | A-2026-202 capture harvest; empty `f20Captures` for INFO |
| EVID-INFO-BCA-CARAPI | SOURCE-DOCUMENTATION-FACT | BCA `carapi.md` — Intent CarAPI; does not document `info_getSystemInfo` |