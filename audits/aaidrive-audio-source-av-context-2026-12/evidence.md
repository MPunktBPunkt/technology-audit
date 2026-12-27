# Evidence ledger — A-2026-193

Schema: `docs/EVIDENCE-CLAIM-MODEL.md`. Prior audit: [A-2026-192](../aaidrive-audio-transport-forensics-2026-12/evidence.md).

---

## AAIdrive source (desk)

| ID | STATUS | SOURCE | LOCATION | OBSERVATION | INTERPRETATION | LIMITATION |
|----|--------|--------|----------|-------------|----------------|------------|
| AUD-AVCTX-001 | FACT | AAIdrive | `AVContextHandler.kt` L44–45 | `av_requestContext` starts with `controller.connectAppManually(app)` | MediaSession bound before AV grant path | — |
| AUD-AVCTX-002 | FACT | AAIdrive | `AVContextHandler.kt` L44–74 | Branch on `shouldRequestAudioContext()` / `currentContext` / `avHandle` | AV RPC only on BT/USB-context policy | — |
| AUD-AVCTX-003 | FACT | AAIdrive | `MusicAppMode.kt` L70–88 | `isBTConnection()` port 4007; `heuristicAudioContext` USB+BT | When Connected uses BT Apps tunnel, request AV context | Comment L11–16 AOAv2 USB audio |
| AUD-AVCTX-004 | FACT | AAIdrive | `MusicApp.kt` L337–356 | `am_onAppEvent` → `av_requestContext` + `FocusEvent` | AM icon = source switch + AV context | — |
| AUD-AVCTX-005 | FACT | AAIdrive | `AppSwitcherView.kt` L91–94 | `onClick` → `av_requestContext(app)` | RHMI list = explicit source pick | — |
| AUD-AVCTX-006 | FACT | AAIdrive | `MusicApp.kt` L381–401 | EntryButton → Spotify or `currentAppInfo` → `av_requestContext` | Media shortcut / bookmark paths | ID5 dwell heuristic |
| AUD-AVCTX-007 | FACT | AAIdrive | `MusicApp.kt` L130–142 | Discovery listener: `getPlayingApp` → `connectAppAutomatically` | Auto-follow playing MediaSession | 5s autoswitch lock after manual |
| AUD-AVCTX-008 | FACT | AAIdrive | `MusicSessions.kt` L137–159 | `getPlayingApp` uses `STATE_PLAYING` + controllable actions | Active session selection rule | Notification access required |
| AUD-AVCTX-009 | FACT | AAIdrive | `AVContextHandler.kt` L77–86 | `av_connectionGranted` → `connectAppAutomatically` if controller null | Grant completes pending connect | — |
| AUD-AVCTX-010 | FACT | AAIdrive | `MusicApp.kt` L448–451 | `globalMetadata.redraw()` gated on context | HU global chrome needs AV grant on BT | — |
| AUD-AVCTX-011 | FACT | AAIdrive | ripgrep music path | No `requestAudioFocus` in `music/` or `carapp/music/` | AV context ≠ AudioFocus coupling | Ducking only in `notifications/AudioPlayer.kt` |
| AUD-AVCTX-012 | FACT | AAIdrive | `MusicAppService.kt` L27–37, L116–135 | `BtStatus` callback → `setMaxBluetoothVolume` only | A2DP watch does not drive AV RPC | Does not prove/disprove A2DP start on PLAY |
| AUD-AVCTX-013 | INFERENCE | AAIdrive | `AVContextHandler.kt` L112–117 + A-2026-192 | PLAY → `MusicController.play()` → `transportControls.play()` | Indirect trigger of OS audio route | C-AVCTX-012 needs field dual-plane |

---

## Referenced field / prior audits

| ID | STATUS | SOURCE | LOCATION | OBSERVATION |
|----|--------|--------|----------|-------------|
| AUD-AVCTX-REF-001 | FACT | idrivelab | `lab-results-20261223-f20-aaidrive-music-deep-analysis.md` | F20 sequence `av_create` → `av_requestConnection` → `av_connectionGranted` → PLAY |
| AUD-AVCTX-REF-002 | FACT | technology-audit | `bmw-av-session-control-vs-audio-2026-11-21` | Field AV control path; audio transport OPEN |
| AUD-AVCTX-REF-003 | REJECTED | technology-audit | A-2026-192 `C-AUDIO-005` / `C-AUDIO-006` | No Etch audio in AAIdrive source |

---

## Caller graph summary (desk)

```text
av_requestContext(app)
  callers:
    - AppSwitcherView.onClick
    - MusicApp.CarAppListener.am_onAppEvent
    - MusicApp.initWidgets EntryButton.onAction
  callee chain:
    - MusicController.connectAppManually(app)
    - AVContextHandler.createAvHandle → av_create
    - carConnection.av_requestConnection(ENTERTAINMENT)

av_connectionGranted (inbound)
  → AVContextHandler.av_connectionGranted
  → optional connectAppAutomatically

av_requestPlayerState / enactPlayerState (inbound or local)
  → MusicController.play|pause
  → av_playerStateChanged (outbound echo)
```