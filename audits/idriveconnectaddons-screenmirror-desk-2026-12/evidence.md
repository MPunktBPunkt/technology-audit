# A-2026-199 — Evidence index

Source pin: **IDriveConnectAddons** `270032d` at `/home/martin/projects/IDriveConnectAddons` (cloned 2026-12-31).

## Desk source IDs

| ID | Location |
|----|----------|
| EVID-ADDON-001 | `screen_mirror/src/main/AndroidManifest.xml` — `carconnection.service`, permissions |
| EVID-ADDON-MANIFEST | same — package `io.bimmergestalt.idriveconnectaddons.screenmirror` |
| EVID-ADDON-CARAPP | `screen_mirror/.../carapp/CarApp.kt` — SAS, AM, RHMI bootstrap |
| EVID-ADDON-CARAPP-SERVICE | `screen_mirror/.../CarAppService.kt` — thread start, jpgQuality on port 4007 |
| EVID-ADDON-PROVIDER | `screen_mirror/.../ScreenMirrorProvider.kt` — VirtualDisplay, JPEG |
| EVID-ADDON-IMAGESTATE | `screen_mirror/.../carapp/views/ImageState.kt` — focus, 531 path, list prompt |
| EVID-ADDON-REQUEST | `screen_mirror/.../RequestActivity.kt` — MediaProjection intent |
| EVID-ADDON-NOTIFICATION | `screen_mirror/.../NotificationService.kt` — FGS + projection lifetime |
| EVID-ADDON-STRINGS | `screen_mirror/src/main/res/values/strings.xml` — 512/513 HU text sources |
| EVID-ADDON-GRADLE | `screen_mirror/build.gradle` — `extractRHMIResources` Smartthings |
| EVID-ADDON-CAPABILITIES | `lib/.../CarCapabilities.kt` — AAIdrive content provider |
| EVID-AA-ADDONS-SERVICE | AAIdrive `addons/AddonsService.kt`, `AddonDiscovery.kt` |
| EVID-AA-SMARTTHINGS-XML | AAIdrive `app/src/main/assets/carapplications/smartthings/rhmi/ui_description.xml` — models 512, 513, 531 |
| EVID-AA-MAP-FLAVOR | AAIdrive `app/src/gmap/.../MapAppService.kt`, `FrameUpdater.kt` (A-2026-188) |

## Field / inbox (no bytes in git)

| ID | Path / reference |
|----|------------------|
| EVID-F20-161427 | iDriveLab `docs/examples/f20-field-20261230-aaidrive-hu-captures/screen-mirror-captures/CAP-20261230-161427/` |
| EVID-F20-143542 | same tree `CAP-20261230-143542/` |
| EVID-A198-LAYERS | iDriveLab `docs/basic/RHMI-SCREEN-MIRROR-F20.md` four-layer model |
| EVID-BTAN-FORENSIC-1117 | bt-analyzer DEEP_FORENSIC Nov 2026 (cited by A-2026-188 C-RHMI-IMG-002) |

## Release artifact (lab host)

- `~/idrive-lab/dist/apks/screen_mirror-release.apk` — installable add-on; source parity with upstream releases, not re-signed in this audit.

## Audit closure matrix (A-2026-199)

Normative summary — see [README.md](README.md). Field follow-up: [OPPORTUNITIES.md § MIRROR-PIPELINE-VERIFY](OPPORTUNITIES.md).

| Layer | FACT (source) | MEASURED (F20) | UNKNOWN / REJECTED |
|-------|---------------|----------------|---------------------|
| App chain split | AAIdrive host+tunnel; add-on SAS/AM/RHMI | CDS **50062**, handle **26** | — |
| Capture pipeline | VirtualDisplay → JPEG → model **531** in code | — | **531** / JPEG on wire; HU shows phone |
| Phone permission | `RequestActivity` / MediaProjection | — | Popup on Etch (**REJECTED**) |