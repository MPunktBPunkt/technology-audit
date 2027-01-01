# Discrepancies

Each item lists sources; resolution is **not** guessed.

## D-AV-01 — BCA diagram parameter names vs Kit

- **Kit:** `av_requestConnection(int handle, AVConnectionType connectionType)`.
- **BCA rhmi-audio mermaid:** sometimes shows `name:string` instead of handle — documentation drift.
- **Resolution:** Trust Kit Etch; mark BCA as **SOURCE-DOCUMENTATION** with typo risk.

## D-AV-02 — README “music control” vs Etch surface

- **User expectation:** AV = full multimedia API.
- **Kit:** Ten symbols, no metadata RPC.
- **Resolution:** **FACT** — multimedia metadata is RHMI/CDS per BCA and AAIdrive code.

## D-AV-03 — F20 005 vs 161554 Spotify

- **005:** AV PLAY sequence measured.
- **161554:** forensic JSON `av_events: []`.
- **Resolution:** Different session windows; **not** contradictory — afternoon path may be RHMI/Audible-heavy without new AV RPC.

## D-AV-04 — model 338 vs AV state

- **Forensics:** 338 changes 11→24 near `av_requestConnection`.
- **Kit:** Player state is `AVPlayerState` on AV RPC, not RHMI model 338.
- **Resolution:** **UNKNOWN** — reject classifying 338 as AV playback enum.

## D-AV-05 — Addons “car multimedia” vs AV

- **UI prose:** may imply BMW wire multimedia queries.
- **bimmerscrobbler code:** CDS ContentProvider only.
- **Resolution:** Label **CDS**, not AV evidence.

## D-AV-06 — Etch inventory “11 AV symbols” vs this audit “10”

- **A-2026-202:** counts ten AV rows in matrix (same methods).
- **Resolution:** **FACT** — ten methods/callbacks; prior informal “11” may count helper `av_requestContext` (not Etch).