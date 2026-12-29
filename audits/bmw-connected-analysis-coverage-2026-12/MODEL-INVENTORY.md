# MODEL-INVENTORY

**Machine-readable:** [model-inventory.yaml](model-inventory.yaml)

## DESCRIPTION model types (SOURCE-DOCUMENTATION-FACT)

| XML type | `modelType` variants | Update RPC |
|----------|---------------------|------------|
| `raIntModel` | — | `rhmi_setData` (state id holder) |
| `raDataModel` | Info, Address, Phonenumber | `rhmi_setData` |
| `raListModel` | Richtext, **EntICDetails**, **EntICPlaylist** | `rhmi_setData` (table) |
| `raImageModel` | — | `rhmi_setData` (bytes / structure) |
| `raGaugeModel` | Progress | `rhmi_setData` |
| `imageIdModel` | IMAGEDB reference | `rhmi_setData` / resource |
| `textIdModel` | TEXTDB reference | `rhmi_setData` |
| `formatDataModel` | format string + nested | `rhmi_setData` |

## RHMIResourceType (Kit enum — SOURCE-CODE-FACT)

DESCRIPTION, TEXTDB, IMAGEDB, TEXTID, IMAGEID, PREINST*, **IMAGEDATA**, IBADB, FLOATDATA, WIDGETDB, ASSETDB — used with `rhmi_setResource` / `checkResource`.

## audioHmiState semantic models

Documented field list in `rhmi-resources.md` (artist, album, cover, **playListModel**, progress, …). Row shape for `playListModel`: 10 fields — **A-2026-194** / F20 State-24 **MEASURED** for text rows; **EntIC** models **UNKNOWN**.

## Instrument cluster

`instrumentCluster` pluginApp section + `EntICPlaylist` / `EntICDetails` list types — desk map **A-2026-195**. F20 IC-A/IC-B: **UNKNOWN**.

## F20 model IDs

Do **not** transfer AAIdrive/Spotify numeric IDs to other vehicles. iDrive Basic DESCRIPTION facts (e.g. 570 @ state 18) are **profile-scoped** — see A-2026-194 **C-BCA-008**.