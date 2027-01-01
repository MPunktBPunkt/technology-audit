# A-2026-194 — BMW RHMI protocol semantics (BMWConnectedAnalysis desk audit)

> **Konsolidiert in [A-2026-207](../bmw-rhmi-complete-2027-01/README.md).** Dieser Ordner bleibt Rohfundus; normativer RHMI-Domänen-Einstieg ist das Complete-Audit.

```yaml
id: bmw-rhmi-connected-analysis-desk-2026-12
audit_id: A-2026-194
title: RHMI protocol facts from BimmerGestalt BMWConnectedAnalysis documentation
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
  - bmw-connected-analysis-coverage-2026-12
  - bmw-rhmi-id5-post-ready-f20-2026-12
  - bmw-rhmi-music-handle23-field-2026-11-21
source_repo: https://github.com/BimmerGestalt/BMWConnectedAnalysis
source_commit: main@2026-12-29 (shallow clone audit)
note: >
  Evidenzklasse SOURCE-DOCUMENTATION-FACT. Keine PKCS#7/Feldbytes in Git.
  Cross-repo normative digest in iDriveLab docs/basic/RHMI-PROTOCOL-REFERENCES.md.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

---

## Executive summary

The **BMWConnectedAnalysis** documentation (same ecosystem as AAIdrive / IDriveConnectKit) states normative RHMI interaction patterns that iDriveLab had previously inferred only from partial wire captures and app code. This desk audit pins those patterns as **documentation facts** and marks **F20 transfer** as open where Basic field tests were methodically incomplete (notably **combinedAction** requires **`setData(targetModel)` before `ackActionEvent`**; prior E22 ack-only attempts).

**Highest impact for next field work:**

1. E22 toolbar state transition test with DESCRIPTION-resolved `targetModel` + ACK + optional `VISIBLE` event 11.
2. List IMAGEDATA test on **`hmiState` 18 / model 570**, not `audioHmiState` 24.
3. Property overrides on State 23 toolbar using IDs **1=ENABLED, 2=SELECTABLE, 3=VISIBLE**.

## iDriveLab integration

| Artifact | Path |
|----------|------|
| Operator digest | [RHMI-PROTOCOL-REFERENCES.md](https://github.com/MPunktBPunkt/iDriveLab/blob/main/docs/basic/RHMI-PROTOCOL-REFERENCES.md) |
| List mechanics + 28.12 epistemics | [RHMI-LIST-MECHANICS.md](https://github.com/MPunktBPunkt/iDriveLab/blob/main/docs/basic/RHMI-LIST-MECHANICS.md) |
| E22 combined-action section | [E22-ACTION-RESEARCH.md](https://github.com/MPunktBPunkt/iDriveLab/blob/main/docs/basic/E22-ACTION-RESEARCH.md) |
| Technology sheet | [technologies/bmw-rhmi/SHEET.md](../../technologies/bmw-rhmi/SHEET.md) |