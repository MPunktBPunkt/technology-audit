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

## Value vs A-2026-188

A-2026-188 closed **Wire = Kit `rhmi_setData` / IMAGEDATA** and F20 **handle-26 control shell**. A-2026-199 closes the gap between that shell and the **add-on image pipeline** (VirtualDisplay → JPEG → **RaImageModel / 531** in SOURCE) without re-opening SAS/tunnel campaigns.

## Closure evidence levels (31 Dec 2026)

Desk audit **closed** — three planes, no “531 is proven on F20” myth:

| Claim | Status |
|-------|--------|
| Add-on owns MediaProjection | **FACT** / SOURCE-CODE |
| Add-on creates VirtualDisplay | **FACT** / SOURCE-CODE |
| Add-on produces JPEG frames | **FACT** / SOURCE-CODE |
| Add-on uses RHMI ImageModel / **531** (DESCRIPTION) | **FACT** / SOURCE-CODE |
| AAIdrive provides host / tunnel | **FACT** / SOURCE-CODE |
| Android popup via MediaProjection | **FACT** / SOURCE-CODE |
| F20 Screen Mirroring context **50062** | **MEASURED** |
| F20 uses handle **26** | **MEASURED** |
| F20 receives model **531** | **UNKNOWN** |
| F20 receives JPEG-IMAGEDATA (mirror) | **UNKNOWN** |
| **531** shows phone image on HU | **UNKNOWN** |
| Popup appears as RHMI/Etch event | **REJECTED** |

## What stays OPEN (field gate)

Single named experiment — full causal chain: **[OPPORTUNITIES.md § MIRROR-PIPELINE-VERIFY](OPPORTUNITIES.md)** (not merely “measure 531 bursts”).

- End-to-end **gmap** AAIdrive map mirror vs add-on on same vehicle session (separate chain; C-ADDON-SM-012).