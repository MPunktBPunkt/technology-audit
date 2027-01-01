# A-2026-203 — BMW AV / Multimedia service audit (Jan 2027)

```yaml
id: bmw-av-multimedia-2027-01
audit_id: A-2026-203
title: BMW AV multimedia Etch plane vs AAIdrive, Addons, RHMI, CDS, and F20 wire
project_id: idrivelab
profile: desk-forensics
environment: mixed
started: 2027-01-01
ended: 2027-01-01
status: closed
standard_version: "0.7.2"
technologies:
  - bmw-etch-rpc
  - bmw-bcl
  - bmw-av
  - bmw-rhmi
  - bmw-cds
  - android-mediasession
related_audits:
  - bmw-etch-service-inventory-2027-01
  - bmw-cds-complete-2027-01
  - bmw-am-complete-2027-01
  - bmw-ver-complete-2027-01
  - f20-rhmi-deep-audit-2026-12
  - aaidrive-audio-transport-forensics-2026-12
  - aaidrive-audio-source-av-context-2026-12
source_pins:
  technology_audit: 85dc06593e838ccff41cc6854402fd41495dc1ad
  idrive_connect_kit: 95492b06d43c06c7b7f322001c4dc636c2cecf28
  bmw_connected_analysis: 9e96ac644c75e4949ebecc253e433d028efb4a91
  aaidrive: 252342d8fed9fea259bf6f11db36367e09064aa7
  idrive_connect_addons: 270032dac044140aafd59ad91723040bd326b232
  idrivelab_corpus: 0ab74b0a09921de710c0ce467524206ce7500632
f20_capture_corpus: iDriveLab docs/examples (f20-field-20261230-aaidrive-hu-captures)
note: >
  AV on Etch is a small control-plane API (connection + player state + HU button events).
  Title/artist/album/cover/browse/search are not AV RPC in Kit or BCA. Regenerate JSON via tools/build_av_audit.py.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Central question

**What is AV in the BMW Connected app protocol technically?**

Answer (evidence-layered): After BCL and Etch RPC on the single `BMWRemoting` service, the `av_*` symbols manage **entertainment audio context** (handle lifecycle implied by `av_create`/`av_dispose`, connection grant/deny, PLAY/PAUSE/STOP reporting, and skip/seek button callbacks). **Metadata, playlists, browse, search, radio station text, and cover bytes** are carried by **RHMI** (models/events/resources), **CDS** (`entertainment.multimedia` and related), and **Android MediaSession**, with translation in AAIdrive — not by additional AV Etch methods in the published Kit contract.

## Evidence model

`FACT` · `SOURCE-DOCUMENTATION` · `SOURCE-CODE` · `F20-MEASURED` · `F20-NOT-CAPTURED` · `INFERENCE` · `UNKNOWN` · `REJECTED` · `HUMAN-OBSERVED` · `DESK-ONLY`

Never equate: AAIdrive implements play · Etch defines play state RPC · F20 saw the RPC · HU visibly changed.

## Results (generated)

| Metric | Value |
|--------|------:|
| AV Etch symbols | **10** |
| AV enums in Kit | **3** (`AVConnectionType`, `AVPlayerState`, `AVButtonEvent`) |
| Symbols **F20-MEASURED** | **4** |
| Symbols **F20-NOT-CAPTURED** | **6** |
| AAIdrive uses (production) | **6** symbols + `av_requestContext` helper → `av_requestConnection` |
| Addons `av_*` usage | **0** |
| User-facing capabilities in matrix | **19** (most metadata/UI = RHMI/CDS/Android) |

## Exit criteria

| Criterion | Status |
|-----------|--------|
| Full AV Etch inventory in `av-api-matrix.json` | yes |
| AAIdrive / Addons / F20 mapping documented | yes |
| CDS vs AV vs RHMI vs MediaSession separated | yes |
| model 338 correlation marked UNKNOWN | yes |
| P0 field experiments listed | yes |
| JSON validates (`tools/validate_av_audit.py`) | yes |

## Artifacts

| File | Role |
|------|------|
| [av-api-matrix.json](av-api-matrix.json) | Per-method Etch inventory |
| [av-capability-matrix.json](av-capability-matrix.json) | User capabilities × planes |
| [AV-API.md](AV-API.md) | Narrative API reference |
| [ARCHITECTURE.md](ARCHITECTURE.md) | Transport → services diagram |
| [F20-AV-COVERAGE.md](F20-AV-COVERAGE.md) | Function × evidence table |
| [UNKNOWN-AV-CALLS.md](UNKNOWN-AV-CALLS.md) | Open protocol gaps |
| [DISCREPANCIES.md](DISCREPANCIES.md) | Cross-source conflicts |

Regenerate: `python3 tools/build_av_audit.py` then `python3 tools/validate_av_audit.py`.