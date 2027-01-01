# Playback control

## BMW Etch (control plane)

| Control | Mechanism | F20 |
|---------|-----------|-----|
| Start / resume | HU `av_requestPlayerState(PLAY)` → app `av_playerStateChanged(PLAY)` | MEASURED 005 |
| Pause / stop | Same with `PAUSE` / `STOP` | NOT CAPTURED isolated |
| Next / previous | `av_multimediaButtonEvent` | NOT CAPTURED |
| Seek | Long press button events | NOT CAPTURED |

## AAIdrive translation

`MusicController.play/pause/skip*` ← AV callbacks; actual audio via app **MediaSession** and typically **Bluetooth A2DP** ([A-2026-192](../aaidrive-audio-transport-forensics-2026-12/README.md)).

## RHMI UI playback

Steering-wheel actions may also appear as **RHMI action events** (e.g. list index 458) — **RHMI action ≠ AV command** unless capture shows both with shared timestamp/handle. Do not merge without wire proof.

## Playlist / queue / selection

`PlaylistCommand` enum exists in `.etch` but is **not** wired to `av_*` methods. Browse/select uses RHMI action IDs — see [AV-RHMI-CDS-MAPPING.md](AV-RHMI-CDS-MAPPING.md).