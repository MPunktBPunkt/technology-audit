# AV Etch API (Kit contract)

**Source:** `IDriveConnectKit/idriveconnectkit-etch/BMWRemoting.etch` (pin in README).

AV is not a second Etch `service` declaration; it is a **method prefix block** on `BMWRemoting`, consistent with [A-2026-202](../bmw-etch-service-inventory-2027-01/README.md).

## Enums

| Enum | Members | Role |
|------|---------|------|
| `AVConnectionType` | `ENTERTAINMENT`, `INTERRUPT`, `FINGERPRINT` | Connection class for `av_requestConnection` |
| `AVPlayerState` | `PLAY`, `PAUSE`, `STOP` | Requested/reported playback state |
| `AVButtonEvent` | skip up/down, long up/down/stop | HU steering-wheel / IC next-prev |

`PlaybackState` and `PlaylistCommand` exist elsewhere in the same `.etch` file but are **not** parameters of `av_*` methods in the Kit slice reviewed.

## Methods and callbacks

| Symbol | Direction | Parameters (summary) | Evidence |
|--------|-----------|----------------------|----------|
| `av_create` | APP→HU | `instanceID`, `id` → `int` handle | SOURCE-DOCUMENTATION; F20-NOT-CAPTURED in corpus |
| `av_requestConnection` | APP→HU | handle, `AVConnectionType` | F20-MEASURED (005) |
| `av_closeConnection` | APP→HU | handle, type | F20-NOT-CAPTURED |
| `av_dispose` | APP→HU | handle | F20-NOT-CAPTURED |
| `av_playerStateChanged` | APP→HU | handle, type, `AVPlayerState` | F20-MEASURED (005) |
| `av_connectionGranted` | HU→APP | handle, type | F20-MEASURED (005) |
| `av_connectionDenied` | HU→APP | handle, type | F20-NOT-CAPTURED |
| `av_connectionDeactivated` | HU→APP | handle, type | SOURCE-CODE in AAIdrive; F20-NOT-CAPTURED |
| `av_requestPlayerState` | HU→APP | handle, type, state | F20-MEASURED (005) |
| `av_multimediaButtonEvent` | HU→APP | handle, `AVButtonEvent` | SOURCE-DOCUMENTATION; F20-NOT-CAPTURED |

## What AV is not (Kit level)

No Etch methods named for title, artist, album, cover bytes, playlist index, browse path, search string, radio frequency, or volume level. BCA assigns those concerns to **RHMI** (`setData`, `triggerEvent`, `multimediaInfoEvent`) and to **Android/C DS** consumption paths — see [AV-RHMI-CDS-MAPPING.md](AV-RHMI-CDS-MAPPING.md).

Machine-readable rows: [av-api-matrix.json](av-api-matrix.json), summary [AV-API-MATRIX.md](AV-API-MATRIX.md).