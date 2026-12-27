# Sources — A-2026-192

Desk forensic review only. No repositories modified except this audit.

| Repo / artifact | Path | Pin | Role |
|-----------------|------|-----|------|
| **AAIdrive** | `/home/martin/projects/AAIdrive` | `7df107028b7024935c7a36bebb52b82903d2c2df` | Primary app under test |
| **IDriveConnectKit** | `/home/martin/projects/IDriveConnectKit` | workspace HEAD (unchanged) | RHMI/Etch helpers; no `av_*` impl |
| **IDriveConnectKitAndroid** | `/home/martin/projects/IDriveConnectKitAndroid` | workspace HEAD | SecurityAccess / Etch client plumbing |
| **iDriveLab** | `/home/martin/projects/idrivelab` | workspace HEAD | `EtchMethods` name catalog; F20 journal analysis docs |
| **iDriveSim** | `/home/martin/projects/idrivesim` | workspace HEAD | AV Etch stub behavior reference |
| **technology-audit** | this repo | current branch | Prior F20/B3 evidence, sheets, bundles |

## Key source files (AAIdrive)

- `app/src/main/java/me/hufman/androidautoidrive/carapp/music/MusicApp.kt`
- `app/src/main/java/me/hufman/androidautoidrive/carapp/music/AVContextHandler.kt`
- `app/src/main/java/me/hufman/androidautoidrive/carapp/music/MusicAppService.kt`
- `app/src/main/java/me/hufman/androidautoidrive/carapp/music/MusicAppMode.kt`
- `app/src/main/java/me/hufman/androidautoidrive/carapp/music/GlobalMetadata.kt`
- `app/src/main/java/me/hufman/androidautoidrive/music/controllers/GenericMusicAppController.kt`
- `app/src/main/java/me/hufman/androidautoidrive/music/MusicBrowser.kt`
- `app/src/main/java/me/hufman/androidautoidrive/music/MusicSessions.kt`
- `app/src/main/java/me/hufman/androidautoidrive/connections/BtStatus.kt`
- `app/src/main/java/me/hufman/androidautoidrive/notifications/AudioPlayer.kt` (notification AudioFocus only)

## Prior audits / sheets cited

- `audits/bmw-av-session-control-vs-audio-2026-11-21/`
- `audits/esp32-bt-analyzer-f20-connected-2026-11-17/`
- `audits/libaudio-signchallenge-pipeline-2026-11-19/`
- `projects/bimmergestalt-idrive-refs/applications/bmw-bcl-handshake.md`
- `technologies/bmw-av/SHEET.md`
- `generated/retrieval/bundles/topic-audio-boundary-dual-plane.yaml`

## Not in scope as code changes

MyBMW APK, Connected Classic binaries, live F20 captures (recommended in README §11).