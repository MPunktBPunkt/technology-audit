# AM Etch API

Normative signatures: **IDriveConnectKit** `BMWRemoting.etch`. Narrative: **BMWConnectedAnalysis** `docs/application-manager.md`.

Results use `_result_<method>` except callbacks. iDriveLab decoder: `protocol/etch/Etch.kt`.

## Method table

| API | Direction | Parameters | Return / callback | Event | Source | F20 |
|-----|-----------|------------|-------------------|-------|--------|-----|
| `am_create` | App→HU | `string deviceId`, `byte[8] bluetoothAddress` | `_result_am_create` → `int` handle | — | DOC+CODE | **MEASURED** |
| `am_addAppEventHandler` | App→HU | `int handle`, `string ident` | void | — | DOC+CODE | **MEASURED** |
| `am_registerApp` | App→HU | `int handle`, `string appId`, `Map values` | void / exception | — | DOC+CODE | **MEASURED** |
| `am_removeAppEventHandler` | App→HU | `int handle`, `string ident` | void | — | CODE | **MEASURED** (005) |
| `am_dispose` | App→HU | `int handle` | void | — | CODE | **MEASURED** (005) |
| `am_showLoadingHint` | App→HU | `int handle` | void | — | CODE (+ BCA spinner narrative) | **NOT CAPTURED** |
| `am_showLoadedSuccessHint` | App→HU | `int handle` | void | — | CODE | **NOT CAPTURED** |
| `am_showLoadedFailHint` | App→HU | `int handle` | void | — | CODE | **NOT CAPTURED** |
| `am_onAppEvent` | HU→App | `int handle`, `string ident`, `string appId`, `AMEvent event` | callback | `AMEvent` | DOC+CODE | **MEASURED** (sparse) |

Full JSON: [am-api-matrix.json](am-api-matrix.json).

## `am_registerApp` values map (BCA)

| Key | Role |
|----:|------|
| 0 | basecore version (typically 145) |
| 1 | Label (menu title) |
| 2 | Icon PNG bytes |
| 3 | Section enum (Multimedia, OnlineServices, VehicleInformation, …) |
| 4 | `true` |
| 5 | weight (ordering) |
| 8 | mainstate ID (often -1) |
| 101–123 | translation labels |

## Rejected / non-API names

| Name | Verdict |
|------|---------|
| `am_sync` | **REJECTED** as Etch — AAIdrive `LabMusicDiagnostics.logAmSync()` writes music-discovery journal entries only ([AAIdrive/docs/lab-music-diagnostics.md](https://github.com/BimmerGestalt/AAIdrive/blob/252342d8/docs/lab-music-diagnostics.md)). |

## Write / control

AM methods are **registration and hint** operations on an existing handle — not vehicle-data writes. No `am_set*` in Kit. Menu updates happen via **repeated `am_registerApp`** with same `appId` (BCA SOURCE-DOCUMENTATION).