# MAP Etch API

Kit: `BMWRemoting.etch`. Narrative: BCA `docs/rhmi-map.md`. All rows: **SOURCE-CODE-FACT** (Kit) + **SOURCE-DOCUMENTATION-FACT** (BCA) unless noted.

## Enums

| Enum | Members (Kit) |
|------|----------------|
| `MapEvent` | `MAP_READY`, `MAP_IMPORT_READY`, `MAP_IMPORT_ABORT`, `MAP_IMPORT_DONE`, `MAP_DELETE_DONE` |
| `MapMode` | `MAP_MODE_ALL_LOCATIONS_WITH_CCP`, `MAP_MODE_ALL_LOCATIONS_WITHOUT_CCP`, `MAP_MODE_HIGHLIGHTED_LOCATION` |

## Methods and event

| API | Direction | Parameters (summary) | Return / callback |
|-----|-----------|------------------------|-------------------|
| `map_create` | App→HU | — | `int` handle |
| `map_dispose` | App→HU | `int handle` | void |
| `map_initializeImport` | App→HU | handle, filename, transferId, size | `int` chunkSize (`_result_`) |
| `map_importData` | App→HU | handle, transferId, seq, `byte[] data` | void |
| `map_abortImport` | App→HU | handle, transferId, reason | void |
| `map_finalizeImport` | App→HU | handle, transferId | void |
| `map_highlight` | App→HU | handle, filename, overlayId, location | void |
| `map_showOverlay` | App→HU | handle, filename, overlayId | void |
| `map_hideOverlay` | App→HU | handle, filename, overlayId | void |
| `map_setMode` | App→HU | handle, `MapMode` | void |
| `map_remove` | App→HU | handle, filename | void |
| `map_onEvent` | HU→App | handle, transferId, `MapEvent` | callback |

F20 column: all **F20-NOT-CAPTURED** — see [MAP-F20-EVIDENCE.md](MAP-F20-EVIDENCE.md).

JSON: [map-api-matrix.json](map-api-matrix.json).