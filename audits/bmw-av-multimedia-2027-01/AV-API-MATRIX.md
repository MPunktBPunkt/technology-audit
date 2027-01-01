# AV API matrix (human view)

Generated from [av-api-matrix.json](av-api-matrix.json). Re-run `tools/build_av_audit.py` after corpus or pin updates.

## Rollup

| wireStatus | Count | Symbols |
|------------|------:|---------|
| F20-MEASURED | 4 | `av_requestConnection`, `av_connectionGranted`, `av_requestPlayerState`, `av_playerStateChanged` |
| F20-NOT-CAPTURED | 6 | `av_create`, `av_closeConnection`, `av_dispose`, `av_connectionDenied`, `av_connectionDeactivated`, `av_multimediaButtonEvent` |

## Per-symbol

See JSON `rows[]` for `sourceDocumentation`, `aaidrive`, `f20Evidence` (captureId, file, line).

**Handle semantics (F20):** Session **005** uses AV handle **1** for ENTERTAINMENT + PLAY sequence (lab-results end-to-end flow). Handle namespace is independent of AM/RHMI handles ([A-2026-201](../bmw-am-complete-2027-01/README.md)).