# F20-EVIDENCE-MATRIX

Rows use **existing** audit / lab-result claims only. Empty cells = **UNKNOWN**.

| Domain | Command / topic | Evidence level | Citation |
|--------|-----------------|----------------|----------|
| SAS | `sas_certificate` / `sas_login` | MEASURED | A-2026-186, F20-SAS reports |
| Transport | BCL RFCOMM + tunnel | MEASURED | A-2026-187 |
| AM | `am_create` / `am_registerApp` | MEASURED | A-2026-191, lab-results |
| RHMI | resource upload / `rhmi_initialize` | MEASURED | A-2026-190, A-2026-191 |
| RHMI | `rhmi_addActionEventHandler(-1)` | MEASURED | A-2026-191 #33 |
| RHMI | State-24 shell / playlist text | MEASURED | lab-results 2026-12-28 |
| RHMI | Music shell handle **24** models 445–447, 451–452, 456, 458, 462 | MEASURED | A-2026-197, 30.12 captures |
| RHMI | Cover **456** 320×320 JPEG/PNG `resourceData` | MEASURED | forensic-image-payloads.json |
| RHMI | Toolbar **458** + PNG **454/455** 65×51 | MEASURED | A-2026-197 |
| RHMI | Model **515** app list text | INFERENCE | correlates; AM projection OPEN |
| RHMI | Mirror handle **26** permission UI 512/513 | MEASURED | CAP-20261230-143542 |
| RHMI | Mirror **frame** IMAGEDATA / model 531 | UNKNOWN | logger-gap; HUMAN-OBSERVED UI |
| RHMI | Toolbar ack without setData | WIRE / negative partial | E22 journals |
| RHMI | combinedAction full chain | UNKNOWN | A-2026-194 OPEN |
| RHMI | Event 11 VISIBLE | UNKNOWN | — |
| RHMI | LISTINDEX / focusEvent | UNKNOWN | — |
| RHMI | `rhmi_setProperty` runtime | PARTIAL | mirror 512/513 measured; general OPEN |
| RHMI | Model 570 visible in state 18 | UNKNOWN | A-2026-194 C-BCA-009 |
| RHMI | IMAGEDATA / fullscreen | PARTIAL wire | A-2026-188 + A-2026-197 music cover |
| CDS | `cds_getPropertyAsync` vehicle keys | MEASURED | A-2026-189 |
| CDS | visibleContext **50030** / **50062** + menuTitle | MEASURED (observation) | A-2026-197 — not RHMI proof |
| AV | Etch audio bytes | REJECTED as transport | A-2026-192 |
| AV | `av_*` control plane | SOURCE-CODE-FACT | A-2026-193 |
| AV | Spotify `av_requestConnection` → PLAY (capture 005) | MEASURED | A-2026-197 window only |
| AV | YouTube/Audible `av_*` in short windows | NOT_OBSERVED | ≠ disproof |
| MAP | all `map_*` | UNKNOWN | — |
| IC | multimediaInfo / EntIC | UNKNOWN | A-2026-195 desk |
| Popup / statusbar triggers | per-DESCRIPTION events | UNKNOWN | A-2026-195 |

**iDrive Basic 0.3.x** can **send** some RHMI calls; that is **not** listed here unless a field report documents HU acceptance/visibility.