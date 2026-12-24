# A-2026-188 — BMW RHMI IMAGEDATA / screen-mirror wire (Dec 2026)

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