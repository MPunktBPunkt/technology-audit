# RHMI cross-audit contradictions (domain)

Resolves **between** the six Dec 2026 partial audits. Intra-audit rows already closed in:

- [id5-post-ready CONTRADICTIONS](../bmw-rhmi-id5-post-ready-f20-2026-12/CONTRADICTIONS.md) (e.g. State 12 vs 16, operator vs replay missions)
- [resource-package CONTRADICTIONS](../bmw-rhmi-resource-package-differential-2026-12/CONTRADICTIONS.md) (digest / cache / READY interpretations)

Those **SUPERSEDED** / **REJECTED** rows are **not** duplicated below — cite the altaudit file when researching history.

| Aussage | Quelle A | Quelle B | Primärevidenz | Bewertung | Korrektur |
| --- | --- | --- | --- | --- | --- |
| All toolbar/cover graphics use **`rhmi_setData` IMAGEDATA** | Early informal summaries | iDriveLab: **443** / **465–475** are `imageIdModel`; JPEG → MALFORMED | iDriveLab `ID5-MIRROR-LAB-PROFILE-CONCEPT`, F20 decode IMAGEID cells | **WIDERSPRUCH aufgelöst** | Route by model type: **456** = IMAGEDATA; **imageIdModel** = int/resource id only ([RHMI-API.md](RHMI-API.md)) |
| Cover identity **456** vs paths **441/453** | [music-handle23](../bmw-rhmi-music-handle23-field-2026-11-21/README.md) “456 (XML) / 441/453” | [imagedata-wire](../bmw-rhmi-imagedata-wire-2026-12/README.md) model **456** 320×320 JPEG | F20 forensic payloads + B3 XML | **kein Widerspruch** | **456** is `raImageModel` wire target; **441/453** are layout component slots in DESCRIPTION (different layer) |
| Static chrome **615** vs dynamic **616–621** | post-ready: image **615**, buttons **616–621** `imageIdModel` | imagedata-wire focuses **456** only | post-ready evidence table | **SCOPE** | **615** = `raImageModel` class in iDriveLab slot table; **616+** = IMAGEID toolbar buttons — complementary audits |
| **`rhmi_setState`** “used on F20” from desk narratives | connected/post-ready discuss state transitions | F20 jsonl harvest: **zero** `rhmi_setState` strings | `f20-end-to-end-protocol-flow-20261230`, A-2026-202 inventory | **WIDERSPRUCH aufgelöst** | Product may call setState; **wire corpus** does not show it — grade **F20-NOT-CAPTURED** ([RHMI-F20-EVIDENCE.md](RHMI-F20-EVIDENCE.md)) |
| Property **1/2 false** means “button visible” | Operator shorthand | XML + wire: id **1** ENABLED, id **2** SELECTABLE | post-ready claims + connected-analysis BCA table | **Terminologie** | Use BCA names in normative text ([RHMI-PROPERTIES.md](RHMI-PROPERTIES.md)) |
| **443** as fullscreen JPEG target | Pre-0.3.12 experiments | CHANGELOG + `Id5RaImageSlot` excludes **443** | iDriveLab @ `0ab74b0` | **REJECTED (historical)** | **443** secured **imageIdModel** — see altaudit post-ready only for mission context; do not reopen |

## Model-type summary (iDriveLab-verified, desk)

| Model ID | Type | setData payload |
|----------|------|-----------------|
| **456** | `raImageModel` | IMAGEDATA (F20-MEASURED) |
| **443** | `imageIdModel` | Int / resource id — **not** JPEG bytes |
| **441, 453, 528, 615** | `raImageModel` (iDriveLab slot table) | IMAGEDATA when used as mirror targets |
| **465–475, 616–621** | `imageIdModel` | IMAGEID / resource identifier |

Cross-check partial audits: **imagedata-wire** + **post-ready** + **music-handle23** agree on **456**; **id5-events** documents **643** imageId binding without contradicting **443** class.