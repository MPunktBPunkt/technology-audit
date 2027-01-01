# A-2026-195 — ID5 DESCRIPTION events, instrument cluster, EntIC (desk audit)

> **Konsolidiert in [A-2026-207](../bmw-rhmi-complete-2027-01/README.md).** Dieser Ordner bleibt Rohfundus; normativer RHMI-Domänen-Einstieg ist das Complete-Audit.

```yaml
id: bmw-rhmi-id5-events-entic-desk-2026-12
audit_id: A-2026-195
title: Spotify ID5 ui_description events API and instrument-cluster dual paths (desk)
project_id: idrivelab
profile: desk-forensics
started: 2026-12-29
ended: 2026-12-29
status: closed
environment: desk
standard_version: "0.7.2"
technologies:
  - bmw-rhmi
  - bmw-etch-rpc
related_audits:
  - bmw-rhmi-connected-analysis-desk-2026-12
  - bmw-rhmi-music-handle23-field-2026-11-21
  - bmw-rhmi-id5-post-ready-f20-2026-12
source_repos:
  - iDriveLab app-basic/src/main/assets/rhmi/id5/ui_description.xml
  - BimmerGestalt/BMWConnectedAnalysis docs/rhmi-events.md
  - AAIdrive GlobalMetadata.kt (SOURCE-CODE corroboration)
  - bt-analyzer B3 Gate B RHMI music forensics (WIRE reference, not Basic)
note: >
  DESCRIPTION-FACT and SOURCE-DOCUMENTATION-FACT only unless cited B3 wire.
  No PKCS#7. F20 Basic transfer OPEN for all IC/popup/statusbar/linkAction claims.
  Cross-repo digest: iDriveLab docs/basic/RHMI-FIELD-PRIORITIES.md and ID5-DESCRIPTION-MAP.md.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

---

## Executive summary

iDriveLab’s authorized Spotify **ID5** bundle (`ui_description.xml`, 92 085 B) defines a complete **eight-event** surface for the main `pluginApp`, an **`instrumentCluster`** block outside any `hmiState`, and two **`linkAction`** primitives (navigate/call). This audit pins those structures as **DESCRIPTION-FACT**, documents that **`multimediaInfoEvent` models (636/637) are not XML-linked to IC `textModel` 540/539**, and correlates **EntICPlaylist** row layout with **AAIdrive** `GlobalMetadata.showQueue` (7 columns) plus **B3** reference wire for `useCaseModel` `"EntICPlaylist"`.

**Recommended field tests (iDriveLab, not part of this audit):** IC-A (540/539), IC-B (636/637 + event 7), statusbar 8, popup 1 — see P1 in `RHMI-FIELD-PRIORITIES.md`. **Do not** field-test linkAction navigate/call during driving.

## Highest impact

1. Treat IC-A and IC-B as **separate** experiments; AAIdrive uses **both** paths in `showSong` (direct IC text + `multimediaInfoEvent.triggerEvent()`).
2. **P0** remains E22 `setData(targetModel)` + ACK before broad list/icon experiments (A-2026-194).
3. Optional desk follow-up: EntICDetails column schema (534) — **OPEN** in this audit; no AAIdrive consumer found.