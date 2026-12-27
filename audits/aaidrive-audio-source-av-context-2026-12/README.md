# A-2026-193 — AAIdrive Audio Source Selection / AV Context (Dec 2026)

```yaml
id: aaidrive-audio-source-av-context-2026-12
audit_id: A-2026-193
title: AAIdrive Audio Source Selection and BMW ENTERTAINMENT AV Context
project_id: bimmergestalt-idrive-refs
related_projects: [idrivelab]
started: 2026-12-27
ended: 2026-12-27
status: closed
profile: desk-forensic
environment: desk
standard_version: "0.7.2"
technologies:
  - bmw-av
  - android-mediasession
  - bmw-rhmi
  - bmw-am
  - bluetooth-a2dp
related_audits:
  - aaidrive-audio-transport-forensics-2026-12
  - bmw-av-session-control-vs-audio-2026-11-21
note: >
  Follow-up to A-2026-192. Scope is how AAIdrive selects an Android MediaSession,
  activates BMW AV ENTERTAINMENT context, and couples HU controls — not whether
  audio bytes travel over Etch (that question is closed in A-2026-192).
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md). Sources: [sources.md](sources.md).

Prerequisite: [A-2026-192](https://github.com/MPunktBPunkt/technology-audit/blob/47f1956/audits/aaidrive-audio-transport-forensics-2026-12/README.md) (`47f1956`) — no Etch audio transport in AAIdrive.

## Exit-Kriterien

| # | Kriterium | Status |
|---|-----------|--------|
| 1 | Caller graph `av_requestConnection(ENTERTAINMENT)` dokumentiert | erfüllt |
| 2 | Music-Source-UI-Pfade (AM, App-Switcher, Entry) → `av_requestContext` | erfüllt |
| 3 | MediaSession-Auswahl (`getPlayingApp`, `connectApp*`) von AV-Context getrennt | erfüllt |
| 4 | `shouldRequestAudioContext` vs reiner MediaController-Pfad | erfüllt |
| 5 | Android AudioFocus ≠ BMW AV ENTERTAINMENT (music path) | erfüllt |
| 6 | A2DP `BtStatus` koppelt nicht an `av_*` | erfüllt |
| 7 | Claims in `claims.yaml` mit Evidence-IDs | erfüllt |

## Executive conclusion

AAIdrive **does not transport audio** over Connected/Etch ([A-2026-192](https://github.com/MPunktBPunkt/technology-audit/blob/47f1956/audits/aaidrive-audio-transport-forensics-2026-12/claims.yaml)). For **which app is “active” on the HU**, the reconstructed control chain is:

```text
User / HU event
    → MusicController.connectAppManually|Automatically (MediaBrowser + MediaSession)
    → AVContextHandler.av_requestContext(app)
         → connectAppManually(app)          # MediaSession ready before/grant
         → av_create (once, BT/USB policy)
         → av_requestConnection(ENTERTAINMENT)
    ← av_connectionGranted
         → connectAppAutomatically if needed
    → av_requestPlayerState / enactPlayerState → transportControls.play()
    → av_playerStateChanged (state echo to HU)
```

Parallel **auto-follow**: `MusicAppDiscovery` listens for session changes; `MusicSessions.getPlayingApp()` picks `STATE_PLAYING` sessions → `connectAppAutomatically` when the playing package changes.

**BMW AV ENTERTAINMENT** and **Android AudioFocus** are **not coupled** on the music path: `AudioFocusRequest` appears only in notification TTS ducking (`AudioPlayer.kt`), not in `MusicController` / `AVContextHandler`.

**Bluetooth A2DP** is monitored (`BtStatus`); `MusicAppService` sets `STREAM_MUSIC` volume when BMW/MINI A2DP output exists — **no** call into `av_requestContext` from BT callbacks.

**RHMI global metadata** (ID5 cover/title on HU chrome) is gated: `globalMetadata.redraw()` runs when USB path skips AV context **or** when `avContext.currentContext == true` after `av_connectionGranted`.

**Product alignment:** AAIdrive README states integration into the car’s **audio context** for resume and hardware buttons — consistent with `av_*` as **session/source routing**, while decode/play stays in the media app + OS A2DP stack ([A-2026-192](https://github.com/MPunktBPunkt/technology-audit/blob/47f1956/audits/aaidrive-audio-transport-forensics-2026-12/README.md) C-AUDIO-007 remains **INFERENCE** until Dual-Plane field correlation).

## Architecture (control planes)

```text
CONTROL PLANE (Etch / RHMI / AM / AV)
┌──────────────────────────────────────────────────────────────┐
│ MusicAppDiscovery → getPlayingApp() → MusicController          │
│ AppSwitcher / am_onAppEvent / Media Entry → av_requestContext │
│ AVContextHandler → av_requestConnection(ENTERTAINMENT)         │
│ HU → av_requestPlayerState / av_multimediaButtonEvent          │
│ MusicController → MediaControllerCompat.TransportControls      │
│ RHMI / AM → metadata, queue, cover (bytes via RHMI, not AV)    │
└──────────────────────────────────────────────────────────────┘

AUDIO PLANE (outside AAIdrive Etch client)
┌──────────────────────────────────────────────────────────────┐
│ Media app → AudioFlinger → Bluetooth A2DP → F20 sink         │
│ (AAIdrive: volume trim on A2DP device only)                    │
└──────────────────────────────────────────────────────────────┘
```

## iDriveLab next step (field)

Locked protocol from [bmw-av-session-control-vs-audio-2026-11-21](../bmw-av-session-control-vs-audio-2026-11-21/) + A-2026-192 § Dual-Plane:

Correlate `av_playerStateChanged(PLAY)` timestamp with **btmon** / **btsnoop** AVDTP START and media packets while Etch shows **no** new bulk audio hypothesis.

Operator narrative: [idrivelab `lab-results-20261227-aaidrive-audio-audit-gesamtbericht.md`](https://github.com/MPunktBPunkt/idrivelab/blob/main/docs/lab-results/lab-results-20261227-aaidrive-audio-audit-gesamtbericht.md).