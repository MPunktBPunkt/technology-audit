# Architecture

Evidence tags: `[F20]` wire measured · `[SRC]` source code · `[DOC]` BCA/Kit · `[INF]` hypothesis.

```
                    BMW Connected Transport [DOC]
                            │
                           BCL [F20]
                            │
                         Etch RPC [F20]
                    (service BMWRemoting)
                            │
        ┌───────────┬───────┼───────┬───────────┐
        │           │       │       │           │
       AM [F20]   RHMI [F20] CDS [F20] AV [F20]   MAP [SRC]
        │           │       │       │
     Menu/reg    UI/models  vehicle  connection
                 events    data     + PLAY/PAUSE
                                    + buttons
                            │
                    Android App Layer [SRC]
                            │
              MediaSession / AudioManager / A2DP [SRC][INF dual-plane]
```

**Not claimed:** Separate physical transport per logical service — only prefix namespaces on one Etch service ([A-2026-202](../bmw-etch-service-inventory-2027-01/ARCHITECTURE.md)).

## Related audits (no duplication)

| ID | Topic |
|----|--------|
| A-2026-200 | CDS properties incl. entertainment |
| A-2026-201 | AM registration vs RHMI handles |
| A-2026-202 | Full Etch symbol inventory |
| A-2026-198 | RHMI wire / models |
| A-2026-192/193 | Audio transport vs AV context |

## P0 field experiments

### EXP-AV-LIFECYCLE

| Field | Value |
|-------|--------|
| Action | Capture from tunnel ready through `av_create` → `av_requestConnection` → idle → `av_closeConnection`/`av_dispose` if invoked |
| Expected wire | `_result_av_create`, `av_requestConnection`, grants/deny, dispose |
| RHMI | Annotate parallel model changes; do not infer AV semantics from models |
| CDS | Note `entertainment.*` timing |
| Success | Every lifecycle symbol either **F20-MEASURED** or confirmed absent in session |

### EXP-AV-PLAYBACK

| Field | Value |
|-------|--------|
| Action | Isolated PLAY, PAUSE, NEXT, PREV with 10s spacing |
| Expected wire | `av_requestPlayerState`, `av_playerStateChanged`, optional `av_multimediaButtonEvent` |
| Human | HU transport controls reflect action |
| Success | Each command class has capture ref or F20-NOT-CAPTURED with reason |

### EXP-AV-METADATA

| Field | Value |
|-------|--------|
| Action | Track change with known title/artist/album/cover |
| Expected wire | RHMI `setData`/events; CDS updates; **no** new AV methods expected |
| Success | Plane per field documented in matrix |

### EXP-AV-RHMI-CORRELATION

| Field | Value |
|-------|--------|
| Action | Single AV callback + simultaneous RHMI capture |
| Success | Timestamp/handle correlation table; model 338 hypothesis tested |

## P1 (deferred)

Playlist/queue, browse, search, radio, volume/focus deep capture, cover transport bytes.

## Recommended next step

**EXP-AV-LIFECYCLE** — `av_create` and teardown are F20-NOT-CAPTURED while connection/PLAY are proven; without create/dispose on wire, handle allocation and session pairing stay **UNKNOWN** and block confident lifecycle claims.