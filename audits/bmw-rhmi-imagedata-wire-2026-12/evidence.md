# Evidence — bmw-rhmi-imagedata-wire-2026-12

| ID | Record | Status |
| --- | --- | --- |
| EVID-AA-FRAMEUPDATER | AAIdrive `FrameUpdater.kt` + `RHMIModelLive.RaImageModel` | pass |
| EVID-KIT-RHMI-IMAGE | IDriveConnectKit `BMWRemoting.etch` rhmi_setData + IMAGEDATA enum | pass |
| EVID-BTAN-FORENSIC-1117 | bt-analyzer `docs/analysis/DEEP_FORENSIC_RHMI_SCREENMIRROR_20261117.md` | pass |
| EVID-F20-14-AA-NO-MIRROR | Inbox `aaidrive-lab-20261214-150421` + `151108` — no mirror journal | pass |
| EVID-IL-F20-30-IMG456 | iDriveLab `forensic-image-payloads.json` model 456 320×320 on handle 24 | pass |
| EVID-IL-F20-30-MIRROR-GAP | iDriveLab CAP-20261230-143542 + HUMAN-OBSERVED mirror visible; no large frame wire | pass |
| EVID-AA-MAP-FLAVOR | AAIdrive `MapAppService` in gmap/mapbox; publish script FLAVOR default gmap | pass |
| EVID-IL-FIELD-REPORT | iDriveLab `lab-results-20261214-f20-vehicle-aaidrive-idrivelab.md` §2 | pass |

## EVID-AA-FRAMEUPDATER

AAIdrive `app/src/main/java/.../maps/FrameUpdater.kt`:

- `VirtualDisplayScreenCapture.compressBitmap` → JPEG.
- `RaImageModel.value = imageData` → `RHMIResourceData(IMAGEDATA, …)`.
- `LabScreenMirrorLog.frameSent(width, height, bytes, dest)`.

Kit `IDriveConnectKit/core/.../RHMIModelLive.kt` `RaImageModel` setter calls `app.setModel` → Etch `rhmi_setData`.

## EVID-KIT-RHMI-IMAGE

`IDriveConnectKit/idriveconnectkit-etch/BMWRemoting.etch`:

- `void rhmi_setData (int handle, int modelId, object value)`
- `enum RHMIResourceType { … IMAGEDATA … }`
- `struct RHMIResourceData (RHMIResourceType type, byte[] data)`

## EVID-BTAN-FORENSIC-1117

External repo path on research host:  
`~/projects/bt-analyzer/docs/analysis/DEEP_FORENSIC_RHMI_SCREENMIRROR_20261117.md`

Key field facts cited:

- `am_registerApp` size 1332 for `io.bimmergestalt.idriveconnectaddons.screenmirror`.
- ~216 KiB burst, resolution ~324×666, during YouTube play (log `19188`).

## EVID-F20-14-AA-NO-MIRROR

`~/idrive-lab/inbox/aaidrive-lab-20261214-150421/`: has `remoting-journal.jsonl`, `sas-wire/`, `rhmi/` — **no** `screen-mirror-journal.jsonl`.

`aaidrive-lab-20261214-151108/`: cumulative journal; grep **no** `screen_mirror` / `frame_sent` (iDriveLab field report §2).

APK deployed was **nomap** (`AAIdrive-labdbg-debug.apk` from nomap build Dec 14).

## EVID-AA-MAP-FLAVOR

- `AAIdrive/app/src/gmap/.../MapAppService.kt` — `LabScreenMirrorLog.pipeline("virtual_display_start", …)`.
- Nomap variant lacks `MapAppService` map capture path.
- iDriveLab docs + MPunktBPunkt/AAIdrive `scripts/publish-lab-apk.sh` documents `FLAVOR=gmapNonalyticsFull` for mirror journal.

## EVID-IL-FIELD-REPORT

[iDriveLab §2 Interpretation Screen Mirroring](https://github.com/MPunktBPunkt/iDriveLab/blob/main/docs/lab-results-20261214-f20-vehicle-aaidrive-idrivelab.md): `kind=map` ≠ mirror.