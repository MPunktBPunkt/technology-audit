# A-2026-192 — AAIdrive Audio Transport Forensics (Dec 2026)

```yaml
id: aaidrive-audio-transport-forensics-2026-12
audit_id: A-2026-192
title: AAIdrive Audio Transport Forensics — source vs field boundary
project_id: bimmergestalt-idrive-refs
related_projects: [idrivelab, esp32-bt-analyzer, pidrive]
started: 2026-12-27
ended: 2026-12-27
status: closed
profile: desk-forensic
environment: desk
standard_version: "0.7.2"
technologies:
  - bluetooth-a2dp
  - avrcp
  - bmw-av
  - bmw-bcl
  - bmw-etch-rpc
  - bmw-rhmi
related_audits:
  - aaidrive-audio-source-av-context-2026-12
  - bmw-av-session-control-vs-audio-2026-11-21
  - esp32-bt-analyzer-f20-connected-2026-11-17
  - libaudio-signchallenge-pipeline-2026-11-19
  - f20-idfrivelab-post-sas-cds-2026-12
note: >
  Desk-only source forensics on local AAIdrive / IDriveConnectKit / idrivelab Etch catalog.
  Does not add new F20 captures. Field A2DP/AVRCP facts are referenced, not re-measured.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md). Sources: [sources.md](sources.md).

## Exit-Kriterien

| # | Kriterium | Status |
|---|-----------|--------|
| 1 | Zentrale Forschungsfrage (Transportpfad) in Executive + Matrix beantwortet | erfüllt |
| 2 | `av_*`-Inventar mit Call-Sites und „Audio-Daten: nein“ | erfüllt |
| 3 | Negative Suche (kein PCM/Codec/Etch-Audio-API in AAIdrive) dokumentiert | erfüllt |
| 4 | Prior-F20 A2DP/AVRCP/AV-Control referenziert, nicht überschrieben | erfüllt |
| 5 | Claims A–F in `claims.yaml` mit Evidence-IDs | erfüllt |
| 6 | Nächster Feldtest (Dual-Plane) spezifiziert | erfüllt |

## Executive conclusion

In den lokal geprüften AAIdrive-Quellen ist **kein End-to-End-Audiostream** über Connected/BCL/Etch nachweisbar: Es gibt weder Encoder (SBC/AAC/MP3/PCM) noch `av_write`/`av_read`-ähnliche APIs noch AudioTrack/MediaPlayer-Pfade, die Bytes in den Etch-Client schreiben. AAIdrive öffnet stattdessen einen **localhost-Etch-Client** (MyBMW-Proxy), führt SAS/RHMI/AM/CDS/AV-**Steuerung** aus und liest Musikzustand über **MediaBrowser/MediaController** bzw. Spotify App Remote — während `MusicAppService` und `BtStatus` die **Bluetooth-A2DP-Verbindung zum BMW/MINI-Gerät** beobachten und `STREAM_MUSIC`-Lautstärke setzen.

Die `av_*`-Fläche in AAIdrive endet bei Session-/Player-State und Tasten (PLAY/PAUSE/SKIP); sie koppelt HU-Anfragen an `MusicController.play()/pause()` und meldet `av_playerStateChanged` zurück — **ohne Audio-Payload**. Metadaten (Titel, Cover als RHMI-Bildbytes, Queue) laufen über **RHMI-Events/Models**, nicht über AV-Datenkanäle.

Damit ist **Hypothese H-B (Connected Audio Transport)** in den App-Quellen **widerlegt**; **H-A/H-C (A2DP für Audiowiedergabe + Connected für Control/Metadata/AV-Fokus)** ist **quellseitig konsistent**, aber der vollständige F20-Pfad „AAIdrive-Session → hörbares A2DP“ bleibt ohne **korrelierte Dual-Plane-Feldmessung** eine **INFERENCE** (Android-Stack + AAIdrive-Design, nicht Wire-Beweis).

Bereits gemessene F20-Fakten (A2DP-Sink, SBC-Bitpool, AVRCP-Browse, kein Cover-Art/AbsVol) stammen aus [A-2026-002 closure / F20 deep forensic](../esp32-bt-analyzer-f20-connected-2026-11-17/) und werden hier **nicht** als AAIdrive-spezifischer Transport bewiesen.

**Kernantwort:** Ist in den lokalen Quellen ein tatsächlicher Audio-**Daten**pfad durch AAIdrive/Connected/BCL/Etch nachweisbar? **Nein.** Nachweisbar bis: MediaSession-Steuerung → RHMI/AM-Metadaten + `av_*`-Control über Etch; Audio-Ausgabe liegt außerhalb dieses Pfads (Android BT-A2DP-Stack, nicht in AAIdrive implementiert).

---

## 1. Architecture overview

```text
┌─────────────────────────────────────────────────────────────────┐
│ Android: Spotify / andere MediaBrowser-Apps                     │
│   → MediaSession (decode & play) → OS AudioFlinger → BT A2DP    │
└────────────────────────────┬────────────────────────────────────┘
                             │ MediaController (IPC)
┌────────────────────────────▼────────────────────────────────────┐
│ AAIdrive MusicController / AVContextHandler                        │
│   play/pause/skip · Metadata · Browse                             │
└─────────────┬───────────────────────────────┬────────────────────┘
              │ RHMI setData / events         │ av_create / requestConnection
              │ AM registerApp                │ av_playerStateChanged (state only)
┌─────────────▼───────────────────────────────▼────────────────────┐
│ localhost:4004|4007|4008  Etch (BMWRemoting)  ← MyBMW BCL proxy   │
└─────────────────────────────┬────────────────────────────────────┘
                              │ BCL (delegiert — nicht in AAIdrive)
┌─────────────────────────────▼────────────────────────────────────┐
│ F20 HU — Decoder vermutlich A2DP-Sink (FIELD, separat belegt)     │
└────────────────────────────────────────────────────────────────────┘
```

| Hypothesis | Source verdict |
|------------|----------------|
| **H-A** A2DP audio + Connected control/metadata | **Supported** (no Etch audio; A2DP monitored in app) |
| **H-B** Encoded audio over Etch/BCL | **REJECTED** in AAIdrive source |
| **H-C** Hybrid | **INFERENCE** (H-A + H-B rejection); F20 E2E correlation **OPEN** |

Transport ports in `MusicAppMode`: USB **4004**, BT **4007**, ETH **4008** — distinct from audio stack.

---

## 2. Android media path

| Step | Location | Evidence |
|------|----------|----------|
| App discovery | `MusicAppDiscovery.kt` | `MediaBrowserServiceCompat` intent scan |
| Connect / control | `MusicBrowser.kt`, `GenericMusicAppController.kt` | `MediaBrowserCompat` + `MediaControllerCompat.TransportControls` |
| Active session | `MusicSessions.kt` | `MediaSessionManager.OnActiveSessionsChangedListener` |
| Metadata → HU UI | `GlobalMetadata.kt`, `PlaybackView.kt` | RHMI `MultimediaInfoEvent`, `RaImageModel` (cover JPEG/PNG bytes) |
| Spotify | `SpotifyAppController.kt` | App Remote + Web API; cover as `Bitmap` → RHMI, not audio stream |

`MusicController.play()` → `MusicAppController.play()` → `transportControls.play()` — **control only**; no PCM in AAIdrive.

`AudioFocus`: only `notifications/AudioPlayer.kt` (ducking for notification readout), **not** music Etch path.

---

## 3. Bluetooth / A2DP path

| Finding | Status |
|---------|--------|
| `BtStatus` watches `BluetoothProfile.A2DP` + `HEADSET` for BMW/MINI names | **FACT** (source) |
| `MusicAppService.setMaxBluetoothVolume()` requires `TYPE_BLUETOOTH_A2DP` output device | **FACT** (source) |
| No `BluetoothA2dp.setCodecConfig`, no A2DP source implementation | **FACT** (source) |
| F20 A2DP Sink, SBC/AAC/MP3, SBC BP 2–35 (OnePlus) | **MEASURED** (prior audit — see evidence.md) |
| AAIdrive **causes** A2DP streaming | **UNKNOWN** (OS + media app; not coded in AAIdrive) |

`docs/connection.md`: Connected Apps BT link tied to A2DP connect event — **INFERENCE** (product doc), not wire fact.

---

## 4. AVRCP control path

No `AVRCP` symbols in AAIdrive `app/src/main`. AVRCP on F20 is **FIELD MEASURED** independently; must not be equated with Connected `av_*` or AAIdrive code paths.

---

## 5. Connected / BCL / Etch path

| AAIdrive role | FACT |
|---------------|------|
| BCL framer / session | **Delegated** to MyBMW (`bmw-bcl-handshake` inventory) |
| Etch TCP client | `MusicApp` → `LabEtch.open(host, port, listener)` after ATTACHED |
| Payloads in app | SAS, RHMI resources/data, AM, CDS, AV state — **no audio frame API** |

`idrivelab` `EtchMethods.NAMES` lists AV Etch methods through `av_multimediaButtonEvent` — **no** `av_write` / stream methods in catalog.

---

## 6. `av_*` analysis

### Outbound (phone → HU via `BMWRemotingServer`)

| Symbol | File | Role | Audio data? |
|--------|------|------|-------------|
| `av_create` | `AVContextHandler.kt` | Allocate AV handle | No |
| `av_requestConnection(ENTERTAINMENT)` | `AVContextHandler.kt` | Request audio **context** | No |
| `av_playerStateChanged` | `AVContextHandler.kt` | Report PLAY/PAUSE/STOP | No |
| `av_dispose` | tests / implied | Dispose | No |

### Inbound (HU → phone, `CarAppListener` in `MusicApp.kt`)

| Symbol | Maps to |
|--------|---------|
| `av_connectionGranted` | `AVContextHandler.av_connectionGranted()` |
| `av_connectionDeactivated` | pause + drop context |
| `av_connectionDenied` | log |
| `av_requestPlayerState` | enact + echo `av_playerStateChanged` |
| `av_multimediaButtonEvent` | skip / seek |

### Absent in repo search (AAIdrive + idrivelab + idrivesim Etch lists)

`av_write`, `av_read`, `av_send`, `av_receive`, `av_open*`, `av_start*`, `av_stop*` (stream), `av_data*`.

### Field cross-check (prior)

F20 journal: `av_create` → `av_requestConnection` → `av_connectionGranted` → `av_playerStateChanged` PLAY ([idrivelab lab-results 2026-12-23](https://github.com/MPunktBPunkt/iDriveLab/blob/main/docs/lab-results/lab-results-20261223-f20-aaidrive-music-deep-analysis.md)) — **control plane FACT**; does not add Etch audio payload.

---

## 7. Native / JNI analysis

| Component | Audio transport? |
|-----------|------------------|
| AAIdrive APK sources | No `libaudio` / JNI audio bridge to Etch |
| MyBMW `libaudio.so` (prior audit A-2026-011) | **SAS signChallenge** pipeline — **not** streaming |

---

## 8. Hypothesis matrix (closure)

| Question | Result |
|----------|--------|
| Android MediaSession genutzt? | **FACT** |
| MediaMetadata über Connected? | **FACT** (RHMI path) |
| Media Control über Connected? | **FACT** (`av_*` + RHMI actions) |
| Audio Focus über Connected? | **FACT** (AV ENTERTAINMENT context); ≠ audio bytes |
| A2DP tatsächlich verwendet? | **INFERENCE** (monitored + OS routing); F20 AAIdrive-correlated **UNKNOWN** |
| AAIdrive erzeugt Audio-Frames? | **REJECTED** |
| SBC/AAC/MP3-Encoding in AAIdrive? | **REJECTED** |
| Audio-Frames in BCL? | **UNKNOWN** (not in AAIdrive source; field C-AV-003 NOT_PROVEN) |
| Audio-Frames in Etch? | **REJECTED** for AAIdrive implementation |
| `av_*` real genutzt? | **FACT** (control); **REJECTED** as data channel in source |
| End-to-End Connected Audio bewiesen? | **REJECTED** (source) |
| Hybridarchitektur wahrscheinlich? | **INFERENCE** |

---

## 9. UNKNOWN / REJECTED (highlights)

- **REJECTED:** `av_PLAYERSTATE_PLAY` or RHMI metadata ≡ audible stream on Etch ([C-AV-002](bmw-av-session-control-vs-audio-2026-11-21/claims.yaml)).
- **REJECTED:** Post-PLAY BCL bulk on dest 4004 ≡ PCM/A2DP by default ([C-AV-003](bmw-av-session-control-vs-audio-2026-11-21/claims.yaml)).
- **UNKNOWN:** Time-correlated AAIdrive PLAY ↔ A2DP AVDTP START on same phone session.

---

## 10. Remaining gaps

1. Dual-plane capture: AAIdrive `remoting-journal` + phone `btmon`/`btsnoop` on F20 during PLAY.
2. Whether HU requires `av_connectionGranted` before routing **BT** audio (policy), vs cosmetic UI sync.
3. USB AOAv2 audio path on pre-Oreo phones (`MusicAppMode.supportsUsbAudio`) — out of F20 OnePlus 12 baseline.

---

## 11. Recommended next field experiment

**P0 — Dual-plane correlation (no BCL audio fuzzing first):**

1. F20 + AAIdrive debug build (`SAS_WIRE_DEBUG` / `remoting-journal.jsonl` per `docs/lab-music-diagnostics.md`).
2. Shared clock: journal timestamp + `btmon` HCI.
3. Sequence: Music entry → `av_requestConnection` → PLAY → 20 s hold.
4. **Pass:** AVDTP media packets / A2DP streaming on ACL **time-aligned** with `av_playerStateChanged(PLAY)` **without** growth of Etch messages beyond known RHMI/`av_*` hashes (compare `EtchMethods` / sdbm).
5. **Fail kill:** Sustained high-volume BCL DATA on non-RHMI type hashes **only** during playback → re-open H-B with capture artifact.

Operator refs: [method raw BCL/Etch forensic](../method-raw-bcl-etch-forensic-2026-11/) + [B3 dual-plane protocol](../bmw-av-session-control-vs-audio-2026-11-21/README.md).

---

## Decision trace

| Decision | Evidence | Outcome |
|----------|----------|---------|
| Separate audit vs extend A-2026-188 | Scope = transport not RHMI screen | New A-2026-192 |
| Claim hybrid as FACT? | No E2E wire proof | INFERENCE only |
| Field test now? | User brief: source first | Deferred to §11 |