# A-2026-199 — Opportunities from screen_mirror sources (iDriveLab)

Desk conclusions only — no new field claims.

## P0 — Close the frame-transport gap (field)

| Opportunity | Rationale |
|-------------|-----------|
| **MIRROR_CAPTURE A→B** after granted MediaProjection | Source says JPEG on **531**; F20 captures stopped at **512/513**. One capture with `CAPTURE_START` before HU open, Projection OK, moving UI on phone. Success = repeated `BINARY_PAYLOAD` / `valueKind: bytes` on handle **26**, model **531**, distinct `sha256`. |
| Correlate **logcat** `ScreenMirroring` + labdbg `capture.jsonl` | Add-on Etch may share tunnel; Research Capture already logged handle **26** status lines. |

## P1 — iDrive Basic reuse (engineering)

| Opportunity | Add-on pattern | Basic angle |
|-------------|----------------|-------------|
| **Static JPEG on RaImageModel** | `imageModel.value = bytes` | Already in mirror-lab / cover **456** — same Kit API without VirtualDisplay. |
| **Capability-sized canvas** | `RHMIDimensions` from `rhmi_getCapabilities` | Basic can read capabilities post-auth; set image WIDTH/HEIGHT like `ImageState.initWidgets()`. |
| **Permission-gated live path** | `ImageState` list vs image visibility | Mirror-lab profile can mimic state machine before enabling publisher loop. |
| **Separate meta/app id** | Add-on uses own `rhmi_create` identity | Basic could ship a **dedicated** RHMI meta (like addon) vs piggyback on `lab.idrive.basic` music shell — AM/CDS menu placement differs. |
| **No MediaProjection in-car** | Phone grants once, FGS holds token | Basic debug could document “grant on phone first” operator flow identical to add-on `MainActivity` + `RequestActivity`. |

## P2 — iDriveSim / desk

| Opportunity | Notes |
|-------------|--------|
| **liveMirrorBytes** when addon AM registers | Sim already models mirror source; feed JPEG loop from file or generator to validate HU preview path. |
| **Dual-handle sessions** | Music handle **24** + mirror handle **26** concurrently — matches F20 captures with Spotify background + mirror menu. |

## P3 — Not recommended now

| Item | Why skip |
|------|----------|
| Fork add-on into iDrive Basic APK | SAS/app-id policy and signing; keep separate package. |
| Re-audit SAS/tunnel (A-2026-186) | Closed; add-on reuses same `SecurityAccess` as AAIdrive. |
| Full Smartthings APK redistribution | Legal/build constraint; keep `external/` local + AAIdrive asset copy for DESCRIPTION forensics only. |

## AAIdrive host improvements (optional)

- Log add-on package Etch when `AddonsService` binds (today: logcat only).
- Document in lab README that **nomap** never runs `FrameUpdater` — mirror field tests must use **add-on** or **gmap** build explicitly.