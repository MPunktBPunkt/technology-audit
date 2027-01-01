# F20 AV coverage

Corpus: iDriveLab `docs/examples/f20-field-20261230-aaidrive-hu-captures` (+ reference `005`, `audio` excerpts). Harvest: `tools/build_av_audit.py`.

| AV function | Etch API | BCA | AAIdrive | Addons | F20 capture | Status |
|-------------|----------|-----|----------|--------|-------------|--------|
| Play | `av_requestPlayerState` / `av_playerStateChanged` | rhmi-audio | `AVContextHandler` → `MusicController.play` | — | 005, audio | **F20-MEASURED** (PLAY) |
| Pause | same | rhmi-audio | `enactPlayerState(PAUSE)` | — | — | **F20-NOT-CAPTURED** (API exists; no isolated pause capture) |
| Next | `av_multimediaButtonEvent` SKIP_UP | rhmi-audio | `skipToNext` | — | — | **F20-NOT-CAPTURED** |
| Previous | `av_multimediaButtonEvent` SKIP_DOWN | rhmi-audio | `skipToPrevious` | — | — | **F20-NOT-CAPTURED** |
| Seek | long skip events | rhmi-audio | fast-forward/rewind | — | — | **F20-NOT-CAPTURED** |
| Track | — (RHMI/CDS) | multimediaInfoEvent | RHMI `setData` | CDS scrobble | RHMI captures | **RHMI/CDS** — not AV Etch |
| Artist | — | multimediaInfoEvent | RHMI | CDS | CDS path desk+field partial | **mixed** — not AV Etch |
| Album | — | — | RHMI | CDS | partial | **mixed** |
| Cover | — | IMAGEDATA | RHMI model 456 | — | music shell | **F20-MEASURED** (RHMI 456, not AV) |
| Playlist | — | RHMI lists | RHMI browse | — | list models desk | **F20-NOT-CAPTURED** as AV |
| Queue | — | — | MediaSession | — | — | **F20-NOT-CAPTURED** |
| Browse | — | RHMI actions | RHMI | — | browse captures | **RHMI** — not AV |
| Search | — | — | RHMI / app | — | — | **F20-NOT-CAPTURED** |
| Source | `av_requestConnection` type | rhmi-audio | ENTERTAINMENT | CDS `source` int | 005 | **F20-MEASURED** (connection type only) |
| Radio | — | — | not AAIdrive focus | — | — | **UNKNOWN** / out of scope |
| Volume | — | — | `BtStatus` STREAM_MUSIC | — | — | **Android-only** (SOURCE-CODE) |
| Mute | — | — | — | — | — | **F20-NOT-CAPTURED** |
| Audio Focus | `av_create` + connection | rhmi-audio + Android intent doc | `av_requestContext` | — | partial (no `av_create` on wire) | **partial** |

Captures **CAP-20261230-143411**, **143542**, **143741**: no additional `av_*` beyond corpus rollup in forensic JSON. **CAP-20261230-161554**: **zero** `av_*` in window ([EVID-F20-161554-NO-AV](evidence.md)).