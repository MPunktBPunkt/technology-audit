# DOCUMENTATION-INVENTORY

Pinned upstream: `9e96ac6`. Site permalinks mirror `docs/` paths.

| BCA topic | Local file | Protocol area | Existing audit | Doc evidence | F20 |
|-----------|------------|---------------|----------------|--------------|-----|
| Authentication | `authentication.md` | SAS, Binder, P7B extensions | A-2026-186, A-2026-119 | SOURCE-DOCUMENTATION-FACT | MEASURED (SAS chain) |
| Security Access | `authentication.md` § Challenge | `sas_certificate` / `sas_login` | A-2026-186, A-2026-188 | SOURCE-DOCUMENTATION-FACT | MEASURED (sign path) |
| BCL | `protocol-bcl.md` | Framing Cmd=2 → Etch | `bmw-bcl-bt-rfcomm-framing-2026-11-21` | SOURCE-DOCUMENTATION-FACT | MEASURED (RFCOMM) |
| Etch | `protocol-etch.md` | Wire hashes, `ewh` | `bmw-etch-rpc-binary-reassembly-2026-11-21` | SOURCE-DOCUMENTATION-FACT | PARTIAL |
| RHMI lifecycle | `rhmi-resources.md` | `rhmi_create`…`initialize` | A-2026-190, A-2026-191 | SOURCE-DOCUMENTATION-FACT | MEASURED (READY path) |
| RHMI Resources | `rhmi-resources.md` | DESCRIPTION, Text/Image DB | A-2026-190, bimmergestalt checkResource | SOURCE-DOCUMENTATION-FACT | MEASURED |
| RHMI Events | `rhmi-events.md` | Actions, HMI events, params | A-2026-194, A-2026-195 | SOURCE-DOCUMENTATION-FACT | Mostly UNKNOWN |
| RHMI Actions | `rhmi-events.md` | combinedAction chain | A-2026-194 | SOURCE-DOCUMENTATION-FACT | OPEN (setData+ACK) |
| RHMI Models | `rhmi-resources.md` | Model types, audioHmiState | A-2026-194, A-2026-191 | SOURCE-DOCUMENTATION-FACT | PARTIAL (State-24) |
| RHMI States | `rhmi-resources.md` | hmiState, toolbar, popup | A-2026-191, A-2026-195 | SOURCE-DOCUMENTATION-FACT | PARTIAL |
| RHMI Properties | `rhmi-resources.md` | RhmiPropertyType table | A-2026-194 | SOURCE-DOCUMENTATION-FACT | UNKNOWN (runtime override) |
| RHMI Lists | `rhmi-events.md` | LISTINDEX 41, list component | A-2026-194 | SOURCE-DOCUMENTATION-FACT | UNKNOWN |
| RHMI Images | `rhmi-resources.md` | imageIdModel, raImageModel | A-2026-188 | SOURCE-DOCUMENTATION-FACT | PARTIAL (IMAGEDATA wire) |
| RHMI Text | `rhmi-resources.md` | textIdModel, raDataModel | A-2026-191 | SOURCE-DOCUMENTATION-FACT | MEASURED (labels) |
| RHMI Map | `rhmi-map.md` | `map_*` API | — | SOURCE-DOCUMENTATION-FACT | UNKNOWN |
| Audio / AV | `rhmi-audio.md` | `av_*`, triggerEvent 4/577 | A-2026-192, A-2026-193 | SOURCE-DOCUMENTATION-FACT | UNKNOWN (dual-plane OPEN) |
| CDS | `cds.md` | `cds_*` subscribe | A-2026-189 | SOURCE-DOCUMENTATION-FACT | MEASURED (readback) |
| Known Apps | `known-apps.md` | SAS digests, basecores | A-2026-190, IMAGEDB inventory | SOURCE-DOCUMENTATION-FACT | N/A (desk) |
| Car API | `carapi.md` | ContentProvider / assets | — | SOURCE-DOCUMENTATION-FACT | UNKNOWN |
| Application Manager | `application-manager.md` | `am_*` | A-2026-191 | Kit SOURCE-CODE-FACT | MEASURED (register) |
| App behavior / tunnel | `app-behavior.md` | Intent `ACTION_CAR_ACCESSORY` | A-2026-187 | SOURCE-DOCUMENTATION-FACT | MEASURED (tunnel) |
| Speech / TTS | `speech.md` | linkAction readout, CDS `hmi.tts` | — | SOURCE-DOCUMENTATION-FACT | UNKNOWN |
| Instrument Cluster | `rhmi-resources.md` § instrumentCluster; `rhmi-events.md` multimediaInfo | EntIC models | A-2026-195 | SOURCE-DOCUMENTATION-FACT | UNKNOWN |
| Screen / mirror | *(not a dedicated BCA page)* | TERMINALUI_* properties, IMAGEDATA | A-2026-188, bt-analyzer forensic | SOURCE-CODE-FACT (Kit enum) | PARTIAL / UNKNOWN |
| Navigation | `rhmi-events.md` § linkAction navigate | Address raDataModel | — | SOURCE-DOCUMENTATION-FACT | UNKNOWN (no driving tests) |
| Notifications / statusbar | `rhmi-events.md` | trigger events | A-2026-195 | SOURCE-DOCUMENTATION-FACT | UNKNOWN |
| Popup | `rhmi-events.md` | popupEvent | A-2026-195 | SOURCE-DOCUMENTATION-FACT | UNKNOWN |
| Analysis approach | `analysis-approach.md` | Capture methodology | method-raw-bcl-etch | SOURCE-DOCUMENTATION-FACT | N/A |

**Gap:** BCA has **no** dedicated fullscreen/streaming chapter; mirror semantics come from **Kit** `RHMIResourceType.IMAGEDATA`, AAIdrive screen code, and **A-2026-188** wire notes — see [F20-EVIDENCE-MATRIX.md](F20-EVIDENCE-MATRIX.md) § Screen.