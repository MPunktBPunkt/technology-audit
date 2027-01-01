# AV · RHMI · CDS separation

## Per data element

| Data | AV Etch | CDS | RHMI | Android MediaSession |
|------|---------|-----|------|----------------------|
| Title | — | `entertainment.multimedia` / map keys | `multimediaInfoEvent` text models | `MediaMetadata.TITLE` |
| Artist | — | same | textModel2 | `ARTIST` |
| Album | — | same | optional models | `ALBUM` |
| Cover | — | not primary in AV audit | model **456**, `IMAGEDATA` | `ALBUM_ART` |
| Source | connection **type** only | `source` int | status bar events | package / session |
| Playback state (coarse) | `AVPlayerState` | not 1:1 mapped in audit | UI state models | `PlaybackState` |
| Position / duration | — | partial vehicle props | progress models | session position |
| Volume | — | — | — | `AudioManager` |
| Radio station | — | **UNKNOWN** field set | RHMI radio apps | — |

## model 338 (11 → 24)

Observed in forensic correlation **same second** as `av_requestConnection` (CAP-20261230 session). **No** `rhmi_setState` in the three HU jsonl captures analyzed in round-2 forensics.

**Status:** **UNKNOWN** — do **not** label 11/24 as AV player state or RHMI playback enum without Kit/RHMI resource proof. Reference: iDriveLab `lab-results-20261230-aaidrive-capture-forensics-round2.md`, claim **C-AV-007**.

## Architecture hypothesis

```
Transport → BCL → Etch BMWRemoting
                    ├── AM
                    ├── RHMI  ← metadata UI, cover, browse actions
                    ├── CDS   ← vehicle entertainment.* snapshots
                    └── AV    ← focus connection + PLAY/PAUSE + buttons
```

Parallel Android **MediaSession** is the phone-side source of truth AAIdrive translates into RHMI; AV notifies the HU which phone entertainment input is active ([ARCHITECTURE.md](ARCHITECTURE.md)).