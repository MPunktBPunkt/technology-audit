# AV lifecycle (observed fragments only)

No end-to-end F20 capture from tunnel open through `av_dispose` exists in the corpus. Below: **composed from BCA sequence (DESK-ONLY)** plus **F20 partial (005)**.

## F20-measured subsequence (005, Spotify phase)

1. (Prior) SAS + AM + RHMI — see end-to-end lab doc.
2. **APP→HU** `av_requestConnection` handle 1, `ENTERTAINMENT` — F20-MEASURED.
3. **HU→APP** `av_requestPlayerState` PLAY — F20-MEASURED.
4. **HU→APP** `av_connectionGranted` — F20-MEASURED.
5. **APP→HU** `av_playerStateChanged` PLAY — F20-MEASURED.

**Not captured in same corpus harvest:** `av_create` (likely preceded connection but not in jsonl method field harvest), `av_closeConnection`, `av_dispose`, deny/deactivate, button events.

## AAIdrive desk sequence

1. `createAvHandle()` → `av_create(instanceId, ident)` when mode allows.
2. `av_requestContext(app)` → manual MediaSession connect + `av_requestConnection`.
3. Callbacks adjust `MusicController` and echo `av_playerStateChanged`.

## BCA-documented extras (not F20-verified here)

- `av_connectionDenied` if `instanceID` invalid.
- Resume after ignition: `av_connectionGranted` without new `av_requestConnection` if name matches remembered context.

**P0 field:** [EXP-AV-LIFECYCLE](ARCHITECTURE.md#exp-av-lifecycle) — full session from first `av_create` through dispose.