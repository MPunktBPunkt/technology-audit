# RHMI Etch API

Normative signatures: **Kit** `BMWRemoting.etch` @ `95492b06`. Machine table: [rhmi-api-matrix.json](rhmi-api-matrix.json).

Throws (unless noted): `IllegalArgumentException`, `ServiceException`, `SecurityException` on App→HU methods.

## Non-Etch helpers (closed)

| Name | Verdict | Fundstelle |
|------|---------|------------|
| `rhmi_setResourceCached` | Kit extension on `BMWRemotingServer`, **not** in Etch IDL | `IDriveConnectKit` `RHMIUtils.kt` — [A-2026-202](../bmw-etch-service-inventory-2027-01/DISCREPANCIES.md) |
| `rhmi_setDataImageId` | **No symbol** in Kit, BCA, AAIdrive, or iDriveLab repos | Image-id models use **`rhmi_setData`** with `Int` or `RHMIResourceIdentifier` — `RHMIApplicationEtch.setModel` lines 24–35 @ Kit desk |

## Methods and events (19)

### `rhmi_getCapabilities`

| Field | Value |
|-------|-------|
| Direction | App→HU |
| Parameters | `string component`, `int handle` |
| Return | `Map` |
| Source | SOURCE-CODE-FACT (Etch); partial BCA |
| F20 | **MEASURED** |

### `rhmi_create`

| Field | Value |
|-------|-------|
| Direction | App→HU |
| Parameters | `string token`, `RHMIMetaData metaData` |
| Return | `int` (RHMI handle) |
| Source | SOURCE-CODE-FACT + BCA lifecycle |
| F20 | **MEASURED** |

### `rhmi_create_version`

| Field | Value |
|-------|-------|
| Direction | App→HU |
| Parameters | `string token`, `RHMIVersion rhmiVersion`, `RHMIMetaData metaData` |
| Return | `int` |
| Source | SOURCE-CODE-FACT (Etch); AAIdrive **no caller** |
| F20 | **NOT-CAPTURED** |

### `rhmi_initialize`

| Field | Value |
|-------|-------|
| Direction | App→HU |
| Parameters | `int handle` |
| Return | `void` |
| Source | SOURCE-CODE-FACT + BCA |
| F20 | **MEASURED** |

### `rhmi_dispose`

| Field | Value |
|-------|-------|
| Direction | App→HU |
| Parameters | `int handle` |
| Return | `void` |
| Source | SOURCE-CODE-FACT; AAIdrive `MusicApp` / `NotificationApp` / `CarInfoApp` |
| F20 | **NOT-CAPTURED** |

### `rhmi_getState`

| Field | Value |
|-------|-------|
| Direction | App→HU |
| Parameters | `int handle` |
| Return | `int` |
| Source | SOURCE-CODE-FACT; iDriveLab Etch decode only |
| F20 | **NOT-CAPTURED** |

### `rhmi_setState`

| Field | Value |
|-------|-------|
| Direction | App→HU |
| Parameters | `int handle`, `int state` |
| Return | `void` |
| Source | SOURCE-CODE-FACT; iDriveLab `AmMenuClient`, PiDrive lab executor |
| F20 | **NOT-CAPTURED** (no method string in F20 jsonl corpus) |

### `rhmi_checkResource`

| Field | Value |
|-------|-------|
| Direction | App→HU |
| Parameters | `byte[] hash`, `int handle`, `int size`, `string name`, `RHMIResourceType type` |
| Return | `boolean` |
| Source | SOURCE-CODE-FACT + BCA resource docs |
| F20 | **MEASURED** |

### `rhmi_setResource`

| Field | Value |
|-------|-------|
| Direction | App→HU |
| Parameters | `int handle`, `byte[] data`, `RHMIResourceType type` |
| Return | `void` |
| Source | SOURCE-CODE-FACT + BCA |
| F20 | **MEASURED** |

### `rhmi_addActionEventHandler`

| Field | Value |
|-------|-------|
| Direction | App→HU |
| Parameters | `int handle`, `string ident`, `int actionId` |
| Return | `void` |
| Source | SOURCE-CODE-FACT |
| F20 | **MEASURED** |

### `rhmi_addHmiEventHandler`

| Field | Value |
|-------|-------|
| Direction | App→HU |
| Parameters | `int handle`, `string ident`, `int componentId`, `int eventId` |
| Return | `void` |
| Source | SOURCE-CODE-FACT + BCA event tables |
| F20 | **MEASURED** |

### `rhmi_onActionEvent`

| Field | Value |
|-------|-------|
| Direction | HU→App (callback) |
| Parameters | `int handle`, `string ident`, `int actionId`, `Map args` |
| Return | n/a (Etch event) |
| Payload | `actionId` + map args |
| F20 | **MEASURED** |

### `rhmi_onHmiEvent`

| Field | Value |
|-------|-------|
| Direction | HU→App (callback) |
| Parameters | `int handle`, `string ident`, `int componentId`, `int eventId`, `Map args` |
| Return | n/a |
| Payload | `componentId`, `eventId`, map args |
| F20 | **MEASURED** |

### `rhmi_ackActionEvent`

| Field | Value |
|-------|-------|
| Direction | App→HU |
| Parameters | `int handle`, `int actionId`, `int confirmId`, `boolean success` |
| Return | `void` |
| Source | SOURCE-CODE-FACT + BCA combinedAction |
| F20 | **MEASURED** |

### `rhmi_removeActionEventHandler`

| Field | Value |
|-------|-------|
| Direction | App→HU |
| Parameters | `int handle`, `string ident`, `int actionId` |
| Return | `void` |
| Source | SOURCE-CODE-FACT (Etch); **no** AAIdrive / iDriveLab caller |
| F20 | **NOT-CAPTURED** |

### `rhmi_removeHmiEventHandler`

| Field | Value |
|-------|-------|
| Direction | App→HU |
| Parameters | `int handle`, `string ident`, `int componentId`, `int eventId` |
| Return | `void` |
| Source | SOURCE-CODE-FACT (Etch); **no** AAIdrive / iDriveLab caller |
| F20 | **NOT-CAPTURED** |

### `rhmi_setData`

| Field | Value |
|-------|-------|
| Direction | App→HU |
| Parameters | `int handle`, `int modelId`, `object value` |
| Return | `void` |
| Value kinds | Strings, tables, binary IMAGEDATA, ints / resource ids per model type |
| Source | SOURCE-CODE-FACT + BCA + multi-audit F20 |
| F20 | **MEASURED** |

### `rhmi_setProperty`

| Field | Value |
|-------|-------|
| Direction | App→HU |
| Parameters | `int handle`, `int componentId`, `int propertyId`, `Map values` |
| Return | `void` |
| Map shape | Kit client uses key `0` → value in `RHMIApplicationEtch` |
| Source | SOURCE-CODE-FACT + BCA + F20 |
| F20 | **MEASURED** |

### `rhmi_triggerEvent`

| Field | Value |
|-------|-------|
| Direction | App→HU |
| Parameters | `int handle`, `int eventId`, `Map args` |
| Return | `void` |
| Source | SOURCE-CODE-FACT + BCA FocusEvent narrative |
| F20 | **MEASURED** |

## Model-type routing (setData)

| Model class | Example IDs | Wire value | Evidence |
|-------------|-------------|------------|----------|
| `raImageModel` | **456** (cover), 441/453/528/615 in iDriveLab slot table | Binary **IMAGEDATA** | F20-MEASURED for **456**; 441/453/528/615 per iDriveLab `Id5RaImageSlot` + desk XML |
| `imageIdModel` | **443**, **465–475**, 616–621, 643 | `Int` imageId or `RHMIResourceIdentifier` | SOURCE-CODE-FACT Kit `setModel`; F20 IMAGEID refs in captures; **443** documented in iDriveLab ID5 mirror lab — **not** JPEG via setData |

See [RHMI-CONTRADICTIONS.md](RHMI-CONTRADICTIONS.md) for cross-audit alignment on these IDs.