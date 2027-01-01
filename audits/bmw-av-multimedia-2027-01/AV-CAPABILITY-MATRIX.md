# AV capability matrix (human view)

File: [av-capability-matrix.json](av-capability-matrix.json).

## Interpretation

| Plane | Typical data |
|-------|----------------|
| **AV Etch** | Connection grant, PLAY/PAUSE/STOP handshake, skip button events |
| **RHMI** | Now-playing UI models, cover `IMAGEDATA`, browse lists, action handlers |
| **CDS** | `entertainment.multimedia` map (title, artist, album, source id) |
| **Android** | `MediaSession`, `MediaMetadata`, `AudioManager` / focus |

Rows with empty `method` arrays are **not** missing AV APIs in Kit; they document that the user-visible function is implemented outside the `av_*` block.