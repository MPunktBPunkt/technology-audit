# INFO Etch API

Normative: **Kit** `BMWRemoting.etch` @ pin in README.

## Methods

| API | Direction | Parameters | Return | Source | F20 |
|-----|-----------|------------|--------|--------|-----|
| `info_getSystemInfo` | App→HU | `string component` | `Map` (async `_result_info_getSystemInfo`) | **SOURCE-CODE-FACT** (Kit) | **F20-NOT-CAPTURED** |

Throws: `IllegalArgumentException`, `ServiceException`, `SecurityException`.

## Return map semantics

| Topic | Grade | Notes |
|-------|-------|-------|
| Map keys (version, capabilities, serial-like fields) | **UNKNOWN** | Not specified in Kit IDL; no BCA page; no AAIdrive caller |
| Valid `component` strings | **UNKNOWN** | No field capture |

## OSS usage

| Repo | Finding |
|------|---------|
| AAIdrive | **SOURCE-CODE-FACT:** no reference (inventory `aaidrive=false` confirmed) |
| iDriveLab | **SOURCE-CODE-FACT:** `Etch.kt` includes decode symbols `info_getSystemInfo` / `_result_info_getSystemInfo` only |
| IDriveConnectAddons | none |

JSON: [info-api-matrix.json](info-api-matrix.json).