# Unknown AV calls and semantics

| Item | Situation | Status |
|------|-----------|--------|
| `av_create` | AAIdrive calls; BCA documents; **no** method string in F20 jsonl harvest | F20-NOT-CAPTURED |
| `av_dispose` / `av_closeConnection` | Kit + lifecycle implied; no OSS caller in AAIdrive | F20-NOT-CAPTURED |
| `av_connectionDenied` | Documented in BCA; AAIdrive has no handler | F20-NOT-CAPTURED |
| `av_multimediaButtonEvent` | AAIdrive implements; unit tests only on desk | F20-NOT-CAPTURED |
| `av_requestContext` | AAIdrive-only name; maps to `av_requestConnection` | INFERENCE (code); not Etch |
| RHMI model **338** values 11 / 24 | Time-aligned with AV request; no semantic map | **UNKNOWN** |
| `AV_CONNECTION_TYPE_INTERRUPT` / `FINGERPRINT` | Kit enums; AAIdrive uses ENTERTAINMENT only | UNKNOWN on F20 |
| `PlaybackState` / `PlaylistCommand` enums | In `.etch`; not bound to `av_*` | UNKNOWN purpose on wire |
| Pause / skip on F20 | Implemented in AAIdrive; no isolated captures | F20-NOT-CAPTURED |
| Radio metadata via CDS | Addons observe map; radio not validated | UNKNOWN |
| Cover update trigger | RHMI 456 measured; causal chain to AV | UNKNOWN |