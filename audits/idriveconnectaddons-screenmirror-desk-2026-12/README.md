# A-2026-199 — IDriveConnectAddons screen_mirror desk source audit (31 Dec 2026)

```yaml
id: idriveconnectaddons-screenmirror-desk-2026-12
audit_id: A-2026-199
title: BimmerGestalt screen_mirror add-on — source architecture and iDriveLab reuse
project_id: idrivelab
started: 2026-12-31
ended: 2026-12-31
status: closed
profile: desk-source
environment: desk
standard_version: "0.7.2"
technologies:
  - bmw-rhmi
  - bmw-etch-rpc
  - bmw-sas-auth
  - bmw-am
  - bmw-cds
  - android-mediaprojection
related_projects:
  - BimmerGestalt/IDriveConnectAddons
  - me.hufman.androidautoidrive
related_audits:
  - bmw-rhmi-imagedata-wire-2026-12
  - f20-aaidrive-cross-capture-sync-2026-12
  - f20-rhmi-deep-audit-2026-12
source_pin:
  repo: https://github.com/BimmerGestalt/IDriveConnectAddons
  commit: 270032dac044140aafd59ad91723040bd326b232
  module: screen_mirror/
  lab_clone: /home/martin/projects/IDriveConnectAddons
note: >
  Desk review of upstream add-on sources. Does not duplicate Nov field JPEG bursts
  (C-RHMI-IMG-002). Closes the AAIdrive-vs-addon responsibility split and maps HU
  models 512/513 to kit strings. No Smartthings APK bytes in git.
```

**Operator narrative:** [iDriveLab lab-results-20261231-idriveconnectaddons-screenmirror-desk-review.md](https://github.com/MPunktBPunkt/iDriveLab/blob/main/docs/lab-results/lab-results-20261231-idriveconnectaddons-screenmirror-desk-review.md)

| Artifact | Path |
|----------|------|
| Claims | [claims.yaml](claims.yaml) |
| Evidence | [evidence.md](evidence.md) |
| Lab opportunities | [OPPORTUNITIES.md](OPPORTUNITIES.md) |
| Source index | [SOURCES.md](SOURCES.md) |

## Why this audit (vs repeating A-2026-188 / A-2026-198)

| Question | A-2026-188/197/198 | **A-2026-199** |
|----------|-------------------|----------------|
| Wire = `rhmi_setData` IMAGEDATA? | Yes (closed) | Confirms **add-on** uses same Kit path |
| Who owns MediaProjection? | Mentioned | **Claim-level** split: add-on only |
| Chronology HU → phone popup → JPEG | Narrative in lab-results | **Source-anchored** call chain |
| iDrive Basic / PiDrive reuse | Scattered | **[OPPORTUNITIES.md](OPPORTUNITIES.md)** |

**Verdict:** A dedicated desk audit **is worthwhile** — narrow scope, ~12 claims, pins upstream commit, and separates **AAIdrive host** from **add-on RHMI app** without re-opening closed SAS campaigns.

## Headline findings

1. **Separate car app:** `io.bimmergestalt.idriveconnectaddons.screenmirror` runs its own `sas_login`, `am_registerApp`, `rhmi_create` (F20 captures: handle **26**), not the AAIdrive music handle (**24**).
2. **JPEG transport:** `ScreenMirrorProvider` → `imageModel.value = jpeg` → IDriveConnectKit → Etch IMAGEDATA (target model **531** in Smartthings DESCRIPTION used by the add-on).
3. **Phone popup:** Android `MediaProjectionManager.createScreenCaptureIntent()` in `RequestActivity` — **invisible on Etch**; explains successful HUD mirroring with empty frame captures when Projection was granted but logger window missed bytes.
4. **HU permission strings** `Grant mirroring permission` / `Screen mirroring not ready` map to add-on `strings.xml` + RHMI models **512** / **513** in embedded Smartthings `ui_description.xml`.
5. **AAIdrive role:** `AddonsService` discovery + bind of `io.bimmergestalt.carconnection.service` with tunnel `EXTRA_*` only.

## What stays OPEN

- **F20 wire proof** of repeated **531** IMAGEDATA after granted Projection (see C-ADDON-SM-010; gate in [OPPORTUNITIES.md](OPPORTUNITIES.md)).
- End-to-end test with **gmap** AAIdrive map mirror vs add-on on same vehicle session.