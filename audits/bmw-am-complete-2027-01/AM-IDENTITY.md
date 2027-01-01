# AM application identity

Fields below are **only** those documented in BCA or observed on wire.

## `am_registerApp` identity

| Field | Wire | Role |
|-------|------|------|
| `appId` | string arg | Primary AM+RHMI correlation key (BCA: should match RHMI metadata id) |
| Map key 1 | label | Visible menu title |
| Map key 3 | section | Connected menu category |
| Map key 2 | PNG | Icon |
| `ident` (handler) | separate string | Callback routing; **not** the appId |

## Identity matrix (lab apps)

| Android package | AM `appId` | AM event `ident` | RHMI metadata id | SAS asset | Menu evidence |
|-----------------|------------|------------------|------------------|-----------|---------------|
| `lab.idrive.console` | `lab.idrive.console` | `lab.idrive.console.am` | profile-dependent | lab/console | SIM + F20 lab |
| `lab.idrive.basic` | `lab.idrive.basic` | `lab.idrive.basic.am` | `lab.idrive.basic.rhmi` (+ profiles) | basic SAS p7b | **F20-MEASURED** register |
| `io.bimmergestalt.idriveconnectaddons.screenmirror` | `io.bimmergestalt.idriveconnectaddons.screenmirror` | same prefix | same as appId | addon cert | SOURCE-CODE; wire sporadic |
| AAIdrive host | `androidautoidrive.*` prefixes | per-module idents | per RHMI app | AAIdrive SAS | **F20-MEASURED** (YouTube, Audible, …) |

Source: iDriveLab `AmAppSpec` ([EtchCalls.kt](https://github.com/MPunktBPunkt/iDriveLab/blob/0ab74b0/protocol/src/main/kotlin/lab/idrive/protocol/etch/EtchCalls.kt)), Addons `CarApp.kt`, AAIdrive `AMAppList.kt`.

## Vollbild / second entry (same package)

`AmAppSpec.BASIC_MIRROR` reuses **`appId = lab.idrive.basic`** with label **「iDrive Basic Vollbild」** and separate `AmMenuClient` instance ([ID5-VOLLBILD-PLAN.md](https://github.com/MPunktBPunkt/iDriveLab/blob/0ab74b0/docs/basic/ID5-VOLLBILD-PLAN.md)).

| Question | Status |
|----------|--------|
| HU allows two tiles with same `appId`? | **UNKNOWN** |
| HU allows same `appId` + different label only? | **UNKNOWN** |
| Screen Mirror as second tile for Basic? | **UNKNOWN** — separate addon `appId` is the proven pattern |

## SAS relationship

AM registration is observed **after** `sas_login` succeeds on tunnel/RFCOMM (**F20-MEASURED**, A-2026-189). Whether HU cryptographically binds `appId` to SAS whitelist entry is **INFERENCE** from RHMI `setResource` failures — not re-proven here (see A-2026-189 RHMI claims).