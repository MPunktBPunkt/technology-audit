# AAIdrive AV mapping

Pin: `252342d8`. Primary classes: `AVContextHandler.kt`, `MusicApp.kt` (`MusicRemotingClient`).

## Etch → implementation → sinks

| Etch | Called? | Use case | Response / callback | RHMI | CDS | Android MediaSession |
|------|---------|----------|---------------------|------|-----|----------------------|
| `av_create` | yes | Before first `av_requestConnection` when `shouldRequestAudioContext()` | Returns handle | — | — | — |
| `av_requestConnection` | yes | User/app switch via `av_requestContext` | HU callbacks follow | Indirect (music UI) | — | `connectAppManually` first |
| `av_playerStateChanged` | yes | After HU `av_requestPlayerState` and when affirming state | `_result_*` on wire | — | — | Drives `play()` after grant |
| `av_connectionGranted` | callback | HU grants entertainment | Sets `currentContext` | — | — | May `connectAppAutomatically` |
| `av_connectionDeactivated` | callback | Another source wants audio | `controller.pause()` | — | — | pause |
| `av_requestPlayerState` | callback | HU asks PLAY/PAUSE/STOP | Mirrors state via `av_playerStateChanged` | — | — | `MusicController` |
| `av_multimediaButtonEvent` | callback | Wheel / IC skip | skip/seek helpers | — | — | MediaSession transport |
| `av_closeConnection` | no | — | — | — | — | — |
| `av_dispose` | no | — | — | — | — | — |
| `av_connectionDenied` | not handled | — | — | — | — | — |

**Alias:** `av_requestContext(MusicAppInfo)` is **not** an Etch symbol; it logs and calls `av_requestConnection(ENTERTAINMENT)`.

## Metadata / browse / cover (non-AV)

AAIdrive music shell uses **RHMI** (`rhmi_setData`, `rhmi_triggerEvent`, resource ZIP) fed from **MediaController** metadata. No `av_*` call carries title or JPEG. Cross-ref [AV-RHMI-CDS-MAPPING.md](AV-RHMI-CDS-MAPPING.md), [AV-COVER-ART.md](AV-COVER-ART.md).

## Fallback path

When `musicAppMode` disables audio context request, `av_requestContext` still calls `enactPlayerState(PLAY)` without Etch connection — Bluetooth-controller mode ([aaidrive-audio-source-av-context-2026-12](../aaidrive-audio-source-av-context-2026-12/README.md)).