# Radio

## Etch AV

No radio-specific AV methods in Kit `av_*` block. `AVConnectionType` includes `ENTERTAINMENT` and `INTERRUPT`, not “TUNER”.

## AAIdrive

Music app targets streaming/USB/BT via MediaSession; **no** dedicated radio Etch integration in AV handlers reviewed.

## CDS / Addons

`ENTERTAINMENT_MULTIMEDIA` map exposes generic title/artist/source int — whether **FM/DAB** populates these on F20 is **UNKNOWN** in this audit.

## User observation gaps

If Bluetooth/USB metadata appears on HU but radio metadata does not, causes may include: HU source not exposing CDS, AAIdrive not registering radio AM app, or radio using native HU stack only — **not proven** as protocol limitation without **EXP** isolating radio source with CDS+AV+RHMI capture.

Status: **UNKNOWN** until P1 experiment **Radio** (README).