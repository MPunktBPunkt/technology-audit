# CDS Etch API matrix

Normative signatures from **IDriveConnectKit** `BMWRemoting.etch` @ desk (**SOURCE-CODE**). Narrative flow from **BMWConnectedAnalysis** `docs/cds.md` (**SOURCE-DOCUMENTATION**).

iDriveLab wire decoder implements the **read/subscribe** subset only; result callbacks mirror Kit (`_result_cds_*`).

## Methods

| Method | Direction | Parameters | Return / callback | Role | Evidence |
|--------|-----------|------------|-------------------|------|----------|
| `cds_create` | App → HU | `()` | `int` handle | Allocate CDS session handle | SOURCE-CODE, SOURCE-DOCUMENTATION, WIRE-MEASURED (iDriveLab) |
| `cds_getVersion` | App → HU | `()` | `VersionInfo` | CDS API version | SOURCE-CODE, WIRE-MEASURED (iDriveSim stub) |
| `cds_getPropertyAsync` | App → HU | `(int handle, string ident, string propertyName)` | async via property callback / void | One-shot read; also used to prime subscription | SOURCE-CODE, SOURCE-DOCUMENTATION, F20-MEASURED |
| `cds_addPropertyChangedEventHandler` | App → HU | `(int handle, string ident, string propertyName, int intervalLimit)` | void | Subscribe; min interval ms | SOURCE-CODE, SOURCE-DOCUMENTATION, F20-MEASURED |
| `cds_removePropertyChangedEventHandler` | App → HU | `(int handle, string ident, string propertyName)` | void | Unsubscribe | SOURCE-CODE |
| `cds_onPropertyChangedEvent` | HU → App | `(int handle, string ident, string propertyName, string propertyValue)` | callback | JSON payload delivery | SOURCE-CODE, SOURCE-DOCUMENTATION, F20-MEASURED |
| `cds_setPropertyAsync` | App → HU | `(int handle, string ident, string propertyName, string propertyValue)` | void (async result) | **Write** string JSON property | SOURCE-CODE only; BCA cds.md **NOT_FOUND** |
| `cds_setPropertyBinaryAsync` | App → HU | `(int handle, string ident, string propertyName, string propertyValue, byte[] propertyBinaryValue)` | void | **Write** with binary sidecar | SOURCE-CODE only |
| `cds_dispose` | App → HU | `(int handle)` | void | Tear down handle | SOURCE-CODE |

## Read vs subscription vs event

| Mechanism | API | Direction | Notes |
|-----------|-----|-----------|-------|
| **READ** | `cds_getPropertyAsync` | App → HU request; response via same channel semantics as subscription | AAIdrive calls immediately after subscribe ([CDSConnection.kt](https://github.com/BimmerGestalt/AAIdrive/blob/252342d8/app/src/main/java/me/hufman/androidautoidrive/cds/CDSConnection.kt)) |
| **SUBSCRIPTION** | `cds_addPropertyChangedEventHandler` + `intervalLimit` | App → HU | Does **not** guarantee every catalog property is subscribable on every vehicle |
| **EVENT** | `cds_onPropertyChangedEvent` | HU → App | Recurring pushes; F20 ~1000 ms when iDriveLab probe uses `cdsSubscribeIntervalMs=1000` ([A-2026-189](../f20-idfrivelab-post-sas-cds-2026-12/README.md)) |

Per-property **READ_SUPPORT** / **SUBSCRIBE_SUPPORT**: not documented per ident in BCA; treat as **UNKNOWN** unless F20 matrix shows RESPONSE or live subscribe.

## Lifecycle (documented + observed)

```text
AUTHENTICATED Etch session
    → cds_create → handle (e.g. 6, 9, 10 on captures)
    → per property:
         cds_addPropertyChangedEventHandler(handle, ident, name, intervalMs)
         cds_getPropertyAsync(handle, ident, name)   # initial fetch
    → cds_onPropertyChangedEvent(...)              # ongoing
    → cds_dispose(handle)                          # on teardown (SOURCE-CODE; F20 timing UNKNOWN)
```

**Connection:** CDS rides on BMW Connected / Etch after SAS policy on tunnel (same stack as AM/RHMI; separate handles).

**Errors:** JSON payloads may contain `{"error":400}` or `{"error":401}` while still classifying as CDS RESPONSE ([catalog examples](https://github.com/MPunktBPunkt/iDriveLab/blob/0ab74b0/docs/examples/cds-property-catalog.json)).

## Write / command verdict

| Claim | Status | Evidence |
|-------|--------|----------|
| Generic CDS property write API exists in Kit Etch | **FOUND** | `cds_setPropertyAsync`, `cds_setPropertyBinaryAsync` |
| Documented on BCA cds page | **NOT FOUND** | `docs/cds.md` subscription-only |
| Used in AAIdrive / iDriveLab source | **NOT FOUND** | repo grep |
| Observed on F20 with iDriveLab | **UNKNOWN** | no committed write test |
| Observed on wire (other tooling) | **WIRE-MEASURED** (non-F20 campaign) | bt-analyzer B3 `cds_setPropertyAsync` timeline (desk evidence bundle) |

**Statement:** No reliable evidence that **iDriveLab** or **Fahrerprofil** should call CDS write APIs; absence of AAIdrive usage is weak evidence against phone-app write for read-only telemetry.