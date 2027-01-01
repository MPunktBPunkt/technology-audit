# AM F20 evidence

Wire corpus: iDriveLab `docs/examples/f20-field-20261230-aaidrive-hu-captures/**` (AAIdrive on F20). iDriveLab **Basic/Console** F20 AM cited via session audits and lab-results (not all exported as public JSONL).

Machine index: [idrivelab-f20-am-measured.json](idrivelab-f20-am-measured.json).

## Method observation counts (JSONL harvest)

| Method | Frames | F20 grade |
|--------|-------:|-----------|
| `am_create` | 14 | F20-MEASURED |
| `am_addAppEventHandler` | 14 | F20-MEASURED |
| `am_registerApp` | 16 | F20-MEASURED |
| `am_onAppEvent` | 3 | F20-MEASURED |
| `am_removeAppEventHandler` | 1 | F20-MEASURED |
| `am_dispose` | 1 | F20-MEASURED |
| `am_show*` | 0 | F20-NOT-CAPTURED |

## Capability matrix (summary)

| AM capability | Source | AAIdrive | iDriveLab | F20 | HU effect |
|---------------|--------|----------|-----------|-----|-----------|
| create | DOC+CODE | ✓ | ✓ | ✓ | — |
| register | DOC+CODE | ✓ | ✓ | ✓ | tile |
| sync (`am_sync`) | REJECTED | diag | — | n/a | — |
| event | DOC+CODE | ✓ | ✓ | partial | launch |
| menu entry | DOC+CODE | ✓ | ✓ | ✓ | Connected list |
| launch | DOC+CODE | ✓ | ✓ | partial | RHMI opens |
| close | — | partial | partial | UNKNOWN | — |
| second entry | — | — | design | UNKNOWN | — |
| multiple registration | CODE | ✓ | ✓ | ✓ | many handles |
| Screen Mirror AM | CODE | — | — | partial | separate appId |

## Key captures

| Capture | Content |
|---------|---------|
| `005` | YouTube `am_registerApp` handle **1**; `am_dispose` → `am_create` → handle **2**; Spotify **without** register |
| `CAP-20261230-143741` | Audible register |
| `CAP-20261230-7T-MIRROR-V3` | Multiple `am_create` (10, 12); Spotify register handle 12 |
| Session **174135** / post-SAS (A-2026-189) | iDriveLab `am_registerApp` ok — cited in [f20-idfrivelab-post-sas-cds-2026-12](../f20-idfrivelab-post-sas-cds-2026-12/evidence.md) |

## iDriveLab Basic (field)

| Claim | Grade | Citation |
|-------|-------|----------|
| `lab.idrive.basic` AM register accepted | F20-MEASURED | A-2026-189, lab-results 2026-12-15/21 |
| Dual `AmMenuClient` (menu + mirror profile) on one APK | SOURCE-CODE | `CarService.kt` @ 0ab74b0 |
| Two simultaneous tiles same `appId` | **UNKNOWN** | no wire proof |

## Screen Mirror (F20)

| Layer | Evidence |
|-------|----------|
| AM register `io.bimmergestalt.idriveconnectaddons.screenmirror` | SOURCE-CODE; wire **missing** in some mirror capture windows ([lab-results-20261230-f20-screen-mirror-capture-161427](https://github.com/MPunktBPunkt/iDriveLab/blob/0ab74b0/docs/lab-results/lab-results-20261230-f20-screen-mirror-capture-161427.md)) |
| RHMI handle **26** | F20-MEASURED (A-2026-199) |
| JPEG / IMAGEDATA | RHMI layer (A-2026-188) — **not** AM |
| MediaProjection | Android local — **not** AM |