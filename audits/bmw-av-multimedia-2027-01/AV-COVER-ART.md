# Cover art

## F20-measured (RHMI plane)

Music shell contexts show **RHMI model 456** with **320×320** JPEG/PNG style payloads (`IMAGEDATA` / image pipeline) — **F20-MEASURED** in iDriveLab music/Spotify captures.

**Does not imply:** BMW AV RPC carries cover bytes or that model 456 is universal for all HU apps.

## AAIdrive path (SOURCE-CODE)

Cover flows: Android **MediaMetadata** album art → RHMI resource/update path (`rhmi_setData` / image db), not `av_*`.

## AV Etch

Kit AV block: **no** cover field, handle, or binary transfer.

## Update mechanism

Correlation of RHMI image updates vs AV `av_playerStateChanged` vs CDS entertainment map **not fully captured** on F20. Status **UNKNOWN** for strict event/request pairing.

**Experiment:** EXP-AV-METADATA item 4 (cover) + EXP-AV-RHMI-CORRELATION.