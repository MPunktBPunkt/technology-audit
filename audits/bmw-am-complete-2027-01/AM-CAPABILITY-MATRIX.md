# AM capability matrix

Machine-readable: [am-capability-matrix.json](am-capability-matrix.json).

| Capability | API | Status | F20 | Notes |
|------------|-----|--------|-----|-------|
| AM session create | `am_create` | F20_MEASURED | ✓ | Handles 1,2,10,12… |
| Event handler | `am_addAppEventHandler` | F20_MEASURED | ✓ | |
| Menu tile | `am_registerApp` | F20_MEASURED | ✓ | Map keys per BCA |
| Launch event | `am_onAppEvent` | F20_MEASURED | partial | `AM_APP_START` only |
| Loading hints | `am_show*` | SOURCE_ONLY | ✗ | |
| Dispose | `am_dispose` | F20_MEASURED | ✓ | |
| `am_sync` Etch | — | REJECTED | n/a | AAIdrive diagnostic |
| Deferred RHMI | register → rhmi_* | INFERENCE | partial | Shared `appId` |
| Second tile same appId | register×2 | UNKNOWN | ✗ | Basic Vollbild open |
| AM handle = RHMI handle | — | REJECTED | ✗ | |
| Multiple AM handles | `am_create`×N | F20_MEASURED | ✓ | |
| CDS graphicalContext | CDS not AM | F20_MEASURED | ✓ | Parallel signal |

## AM vs CDS vs RHMI

| Property | AM | CDS | RHMI |
|----------|----|-----|------|
| Purpose | App menu + launch | Vehicle/HMI context data | UI protocol |
| App registration | ✓ | — | ✓ (RHMI id) |
| Vehicle properties | — | ✓ | — |
| UI models | — | partial context | ✓ |
| Menu integration | ✓ | context only | ✓ after open |
| Events | ✓ | ✓ | ✓ |
| Read | n/a | ✓ | ✓ |
| Write | register/update tiles | Kit write APIs | setData/setProperty |
| F20 measured | partial | CDS: 110 VALUE / 181 wire ([A-2026-200](../bmw-cds-complete-2027-01/README.md)) | yes (A-198) |