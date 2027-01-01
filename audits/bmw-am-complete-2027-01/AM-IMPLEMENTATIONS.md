# AM implementations

## BMWConnectedAnalysis

- **Doc:** `docs/application-manager.md` @ `9e96ac6`
- **Grade:** SOURCE-DOCUMENTATION only

## IDriveConnectKit

- **Etch:** 9 AM symbols ([am-api-matrix.json](am-api-matrix.json))
- **AMEvent:** `AM_APP_START` only in etch source

## AAIdrive

| Area | Files | Pattern |
|------|-------|---------|
| Music / notifications list | `carapp/AMAppList.kt` | `am_create` → handler → `am_registerApp` per `MusicAppInfo` |
| Notifications | `NotificationApp.kt` | dedicated AM handle |
| Car Information | `CarInfoApp.kt` | VehicleInformation section |
| Music playback | `MusicApp.kt` | `am_onAppEvent` → AV + RHMI |
| Diagnostics | `lab/LabMusicDiagnostics.kt` | **`am_sync` journal** (not Etch) |

**Workarounds (SOURCE-CODE, not BMW requirements):** ID5 Spotify exclusion from AM register while still showing in UI models; lab music journal for triage.

## IDriveConnectAddons — Screen Mirror

`screen_mirror/.../CarApp.kt`:

1. `sas_certificate` / `sas_login`
2. `am_create` + `am_addAppEventHandler`
3. `am_registerApp` — Multimedia section, weight 1500, title from resources
4. `rhmi_create` + DESCRIPTION + IMAGEDB + `rhmi_initialize` — **separate handle**
5. CDS subscription for capabilities / graphical context
6. `am_onAppEvent` → mirror entry callback

**AM role:** menu entry + launch hook. **RHMI role:** UI + IMAGEDATA. **MediaProjection:** Android capture → JPEG → RHMI ([A-2026-199](../idriveconnectaddons-screenmirror-desk-2026-12/README.md)).

## iDriveLab

| Component | Role |
|-----------|------|
| `protocol/etch/EtchCalls.kt` `MenuCalls` | Wire encoders for AM create/register |
| `AmAppSpec` | BASIC, LAB, BASIC_MIRROR identities |
| `feature-rhmi/AmMenuClient` | One AM entry + optional RHMI bootstrap + menu event flow |
| `app-basic/CarService` | Primary `AmMenuClient`; optional second for Vollbild profile |

**Lineage:**

| Part | Origin |
|------|--------|
| Wire framing / map keys | Reverse engineering + AAIdrive parity |
| `AmMenuClient` RHMI bootstrap | iDriveLab (AAIdrive-inspired sequencing) |
| Dual mirror client | iDriveLab product design (0.5.x) |

## Gauge App

EntryNav2 stack focuses on **CDS** gauges — **no AM consumer** in audited paths (not primary for this audit).