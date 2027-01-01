# Android MediaSession vs BMW AV

## Pure Android (AAIdrive)

- `MediaController` / `MediaSession` for transport and metadata.
- `AudioManager` / `STREAM_MUSIC` volume in `MusicAppService` (`BtStatus`) — not Etch.
- Optional lab mode without `av_requestConnection` (Bluetooth controller).

## Pure BMW (Etch)

- `av_create`, `av_requestConnection`, player state RPC, multimedia button callbacks.

## Translation locus

| Step | Layer |
|------|--------|
| User picks Spotify in HU | AM + RHMI (registration/shell) |
| HU grants phone entertainment | **AV** callbacks |
| Phone starts playback | **MediaSession** `play` |
| Title on HU | **RHMI** `setData` + events (BCA) |
| Scrobbler add-on | **CDS** provider read |

**Reject:** Treating MediaSession metadata as proof of AV RPC fields.

Desk reference: [aaidrive-audio-source-av-context-2026-12](../aaidrive-audio-source-av-context-2026-12/README.md).