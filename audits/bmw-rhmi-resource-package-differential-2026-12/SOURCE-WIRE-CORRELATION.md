# Source-to-Wire Correlation

## Music (reference) — AAIdrive → F20

```mermaid
sequenceDiagram
  participant Src as AAIdrive assets spotify/bmw
  participant Svc as MusicAppService
  participant Kit as rhmi_setResourceCached
  participant HU as NBT Evo RHMI

  Svc->>Svc: supportsId5Playback → spotify folder
  Src->>Kit: DESCRIPTION TEXTDB IMAGEDB bytes
  Kit->>HU: rhmi_create music metadata
  Kit->>HU: checkResource per type
  Note over HU: B3 all true Dec lab skip setResource
  Kit->>HU: rhmi_initialize
  HU-->>Kit: handlers / runtime setData
```

| Step | B3 H23 | AAIdrive lab 2026-12-14 | Basic basic-minimal F20 |
| --- | --- | --- | --- |
| AM | (parallel 5 apps) | am_registerApp music | am_registerApp |
| rhmi_create | 23 | 1× journal | 21 |
| checkResource DESC | true | (helper only) cache path | **false** BOOL |
| setResource DESC | not called | not called (cached) | **failed** ~56 ms |
| checkResource TEXT/IMAGE | true / true | cached | **not reached** |
| initialize | yes | yes | **not reached** |

**Client helper vs wire:** Journals record `rhmi_setResourceCached` (IDL helper). B3 raw shows explicit `rhmi_checkResource` + zero `rhmi_setResource` on H23.

## B3 — eleven checkResource attribution

| # | Handle | App id (create map) | Resource |
| --- | ---: | --- | --- |
| 1 | 21 | calendar | DESCRIPTION |
| 2 | 21 | calendar | TEXTDB |
| 3 | 21 | calendar | IMAGEDB |
| 4 | 22 | readout/carinfo | DESCRIPTION |
| 5 | 23 | music | DESCRIPTION |
| 6 | 23 | music | TEXTDB |
| 7 | 23 | music | IMAGEDB |
| 8 | 24 | map/smartthings layout | DESCRIPTION |
| 9 | 24 | map | IMAGEDB |
| 10 | 25 | screenmirror | DESCRIPTION |
| 11 | 25 | screenmirror | IMAGEDB |

Aggregates in `session.json` (`rhmi_checkResource`: 11) **must not** be labeled Music-only.

## December journals — de-duplication

| Artifact | Lines | Music bootstraps | setResourceCached (music) |
| --- | ---: | ---: | ---: |
| `150421` remoting-journal | 147 | 1 | 3 |
| `151108` remoting-journal | 323 | 2 (cumulative file) | 6 total (3+3) |

Treat `151108` as **one inbox export containing two logical AAIdrive sessions**; do not add 147+323 RPC counts as independent field days.

## Runtime models (Music, after initialize)

From B3 handle 23: dynamic strings/images via `rhmi_setData` (models 444–447, cover 456, IMAGEID/TEXTID refs to DB entries). Static chrome from IMAGEDB/TEXTDB loaded at init — **not** re-uploaded in B3.