# Evidence ledger — A-2026-192

Schema: `docs/EVIDENCE-CLAIM-MODEL.md`. Status: FACT | MEASURED | INFERENCE | UNKNOWN | REJECTED.

---

## Prior field evidence (referenced, not re-run)

| ID | STATUS | SOURCE | LOCATION | OBSERVATION | INTERPRETATION | LIMITATION |
|----|--------|--------|----------|-------------|----------------|------------|
| AUD-AUDIO-REF-001 | MEASURED | esp32-bt-analyzer F20 | `audits/esp32-bt-analyzer-f20-connected-2026-11-17/README.md` §13 | A2DP Sink 1.3; SBC bitpool; Spotify stream in capture `19188` | F20 plays BT audio via A2DP | Not tied to AAIdrive binary |
| AUD-AUDIO-REF-002 | MEASURED | esp32-bt-analyzer F20 | `projects/esp32-bt-analyzer/applications/bmw-nbt-evo.md` | SBC 2..53; OnePlus SBC seid=1 BP 2..35; AAC/MP3 offered | Codec negotiation FACT on this HU/phone pair | AAIdrive not in loop |
| AUD-AUDIO-REF-003 | MEASURED | esp32-bt-analyzer F20 | same audit README §14 | AVRCP 1.5 browse; cover art false; abs vol false | AVRCP = BT control/metadata plane | Not AAIdrive code |
| AUD-AUDIO-REF-004 | FACT | B3 field | `audits/bmw-av-session-control-vs-audio-2026-11-21/` | `av_*` PLAY control without Etch PCM proof | AV control ≠ audio transport | Relay topology |
| AUD-AUDIO-REF-005 | FACT | F20 journal | idrivelab `lab-results-20261223-f20-aaidrive-music-deep-analysis.md` | `av_create`…`av_playerStateChanged` during Audible session | AAIdrive uses AV on F20 | Journal = control events |
| AUD-AUDIO-REF-006 | NOT_PROVEN | B3 field | `claims.yaml` C-AV-003 | Post-PLAY bulk dest 4004 | Not default audio stream classification | Still open globally |

---

## AAIdrive source evidence (desk)

| ID | STATUS | SOURCE | LOCATION | OBSERVATION | INTERPRETATION | LIMITATION |
|----|--------|--------|----------|-------------|----------------|------------|
| AUD-AUDIO-001 | FACT | AAIdrive | `MusicApp.kt` L69–76 | `LabEtch.open` → `sas_certificate` / `sas_login` on localhost port | Etch app path for Connected proxy | No BCL in app |
| AUD-AUDIO-002 | FACT | AAIdrive | `MusicApp.kt` L174–186 | `rhmi_create`, `rhmi_setResourceCached`, `rhmi_initialize` | RHMI UI over Etch | UI + metadata transport |
| AUD-AUDIO-003 | FACT | AAIdrive | `GlobalMetadata.kt` L49–90 | `MusicController.getMetadata()` → RHMI text events | Title/artist to HU via RHMI | Not audio frames |
| AUD-AUDIO-004 | FACT | AAIdrive | `GenericMusicAppController.kt` L75–88 | `transportControls.play/pause/skip` | Controls MediaSession of source app | Audio stays in source app |
| AUD-AUDIO-005 | FACT | AAIdrive | `AVContextHandler.kt` L34–107 | `av_create`, `av_requestConnection`, `av_playerStateChanged` only | AV = session/state control | No read/write stream APIs |
| AUD-AUDIO-006 | FACT | AAIdrive | `AVContextHandler.kt` L112–117 | `enactPlayerState` → `controller.play/pause` | HU PLAY maps to MediaSession | Indirect audio trigger |
| AUD-AUDIO-007 | FACT | AAIdrive | `MusicApp.kt` L292–333 | Inbound `av_*` callbacks delegate to `AVContextHandler` | HU-driven control surface | — |
| AUD-AUDIO-008 | REJECTED | AAIdrive | ripgrep `app/src/main` | No `AudioTrack`, `MediaPlayer`, `ExoPlayer`, SBC/AAC encode | App does not encode/decode music | — |
| AUD-AUDIO-009 | REJECTED | AAIdrive | ripgrep `app/src/main` | No `av_write`, `av_read`, `av_send`, `PCM`, `audioFrame` | No Etch audio payload API usage | BMWRemoting .jar not in tree |
| AUD-AUDIO-010 | FACT | AAIdrive | `MusicAppService.kt` L116–135 | On BMW A2DP: set `STREAM_MUSIC` to max when BT A2DP output exists | App explicitly couples to A2DP route | Does not start A2DP |
| AUD-AUDIO-011 | FACT | AAIdrive | `BtStatus.kt` L63–75 | `isA2dpConnected` for BMW/MINI device names | BT readiness gate | Monitoring only |
| AUD-AUDIO-012 | FACT | AAIdrive | `MusicAppMode.kt` L46–88 | Ports 4004/4007/4008; `shouldRequestAudioContext` USB or BT | Audio **context** policy separate from USB audio bytes | Heuristic USB audio flag |
| AUD-AUDIO-013 | FACT | AAIdrive | `MusicAppMode.kt` L11–16 comment | BT vs USB AOAv2 audio scenarios documented in code | Authors intend split transport | Comment ≠ field proof |
| AUD-AUDIO-014 | FACT | AAIdrive | `PlaybackView.kt` / `SpotifyAppController.kt` | Cover art as `RaImageModel` / Base64 JPEG | Image bytes over RHMI | Not music codec stream |
| AUD-AUDIO-015 | INFERENCE | AAIdrive | `docs/faq.md` L40–41 | FAQ: USB control + Bluetooth listening | Product intent aligns with hybrid | Not SOURCE FACT per audit rules |
| AUD-AUDIO-016 | FACT | technology-audit | `projects/bimmergestalt-idrive-refs/applications/bmw-bcl-handshake.md` §3.1 | AAIdrive: no BCL transport; Etch client only | BCL audio search must target MyBMW, not AAIdrive | — |

---

## Stack catalog / simulator (desk)

| ID | STATUS | SOURCE | LOCATION | OBSERVATION | INTERPRETATION | LIMITATION |
|----|--------|--------|----------|-------------|----------------|------------|
| AUD-AUDIO-020 | FACT | idrivelab | `protocol/.../Etch.kt` `EtchMethods.NAMES` | AV methods listed through `av_multimediaButtonEvent` | Etch names known for decode | Existence ≠ F20 audio |
| AUD-AUDIO-021 | FACT | idrivesim | `EtchSasStub.cs`, `RhmiBehavioralSimulator.cs` | AV stubs grant connection + player state | Simulator control plane only | Stub ≠ production audio |
| AUD-AUDIO-022 | FACT | prior audit | `audits/libaudio-signchallenge-pipeline-2026-11-19/` | `libaudio.so` = SAS PKCS#12 signing | `AudioModule` naming ≠ streaming | MyBMW native |

---

## Negative search record (desk)

Full-tree ripgrep (AAIdrive `app/src`, case-insensitive) for: `av_write`, `av_read`, `av_stream`, `avData`, `encodedAudio`, `audioFrame`, `BluetoothCodec`, `AVRCP`, `requestAudioFocus` (music module), `SBC`, `bitpool` → **no music-transport hits** except exclusions in AUD-AUDIO-008/009.