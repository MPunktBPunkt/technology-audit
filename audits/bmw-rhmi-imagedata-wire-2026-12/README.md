# A-2026-188 — BMW RHMI IMAGEDATA / screen-mirror wire (Dec 2026)

> **Konsolidiert in [A-2026-207](../bmw-rhmi-complete-2027-01/README.md).** Dieser Ordner bleibt Rohfundus; normativer RHMI-Domänen-Einstieg ist das Complete-Audit.

```yaml
id: bmw-rhmi-imagedata-wire-2026-12
audit_id: A-2026-188
title: Live graphics use rhmi_setData IMAGEDATA; nomap labdbg has no mirror journal
project_id: idrivelab
related_projects: [bimmergestalt-idrive-refs, esp32-bt-analyzer]
started: 2026-12-14
ended: 2026-12-14
status: closed
profile: mixed
environment: mixed
standard_version: "0.7.2"
technologies:
  - bmw-rhmi
  - bmw-etch-rpc
  - bmw-sas-auth
related_audits:
  - bmw-connected-sas-auth-2026-11-06
note: >
  Consolidates Nov 2026 field forensic (bt-analyzer DEEP_FORENSIC) with Dec 2026
  F20 negative for nomap screen-mirror-journal. No JPEG bytes in git.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Question

How does **arbitrary / live graphics** reach the HU, and what did **Dec 2026 F20** prove about AAIdrive **screen mirroring**?

## Verdict

| Mechanism | Claim level |
| --- | --- |
| Bytes on wire = **`rhmi_setData`** with **`RHMIResourceType.IMAGEDATA`** (JPEG typical) | **STRONG** (Kit + AAIdrive `FrameUpdater`) |
| Full-screen mirror add-on `io.bimmergestalt.idriveconnectaddons.screenmirror` + ~216 KiB bursts on F20 | **STRONG** (Nov field forensic) |
| AAIdrive **nomap** labdbg on F20 **Dec 14** produced **no** `screen-mirror-journal.jsonl` | **FACT** |
| Maps **VirtualDisplay** mirror requires **gmap/mapbox** build | **STRONG** (source flavor split) |

Developer narrative: [RHMI-GRAPHICS-AND-SCREEN-MIRROR-DEVELOPER-GUIDE.md](https://github.com/MPunktBPunkt/iDriveLab/blob/main/docs/RHMI-GRAPHICS-AND-SCREEN-MIRROR-DEVELOPER-GUIDE.md).

## What stays OPEN

End-to-end **gmap** `frame_sent` journal on F20 after Maps API key + field upload (not done Dec 14).

## Addendum 30.12.2026 (A-2026-197)

| Topic | Verdict |
| --- | --- |
| Music cover **456** IMAGEDATA 320×320 on handle **24** | **MEASURED** (30 Dec captures) |
| HUD mirror **visible** (operator) | **HUMAN-OBSERVED** — not wire |
| Mirror **frame** bytes / model **531** on F20 | **UNKNOWN** in wire (see C-RHMI-IMG-008/009) |
| Nov addon ~216 KiB bursts vs Dec CDS **50062** | **Do not conflate** — parallel paths |

Sync: [technology-audit-sync-20261230.md](../../docs/lab-results/technology-audit-sync-20261230.md).

## Addendum 31.12.2026 (A-2026-199)

Desk source audit for **BimmerGestalt `screen_mirror`** add-on (`IDriveConnectAddons` **`270032d`**): confirms MediaProjection → VirtualDisplay → **RaImageModel 531** chain and AAIdrive **AddonsService** host role only. See [A-2026-199](../idriveconnectaddons-screenmirror-desk-2026-12/README.md). Does not change C-RHMI-IMG-002 (Nov bursts) or C-RHMI-IMG-010 status.