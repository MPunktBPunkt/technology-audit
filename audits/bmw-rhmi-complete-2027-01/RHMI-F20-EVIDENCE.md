# RHMI F20 evidence

Harvest basis: [A-2026-202](../bmw-etch-service-inventory-2027-01/etch-service-inventory.json) `methodEvidence` and capture ids in [etch-api-matrix.json](../bmw-etch-service-inventory-2027-01/etch-api-matrix.json). Corpus: iDriveLab `docs/examples/**` f20-field and AAIdrive HU capture bundles (Dec 2026).

**Trusted counts:** `f20_measured_count = 13`, `f20_not_captured_count = 6` — validated by [tools/validate_rhmi_matrix.py](tools/validate_rhmi_matrix.py).

## F20-MEASURED (13)

| Symbol | Captures (sample) | Partial audits |
|--------|-------------------|----------------|
| `rhmi_getCapabilities` | CAP-20261230-7T-MIRROR-V3, CAP-20261230-7T-SPOTIFY | resource-package-differential |
| `rhmi_create` | CAP-20261230-7T-*, session-20261216-* | imagedata, post-ready, resource-pkg |
| `rhmi_initialize` | CAP-20261230-7T-* | post-ready, resource-pkg |
| `rhmi_checkResource` | CAP-20261230-7T-* | resource-pkg |
| `rhmi_setResource` | CAP-20261230-7T-*, session-20261216-* | resource-pkg, imagedata |
| `rhmi_addActionEventHandler` | CAP-20261230-7T-* | post-ready, resource-pkg |
| `rhmi_addHmiEventHandler` | CAP-20261230-7T-* | id5-events, post-ready |
| `rhmi_onActionEvent` | 005, CAP-20261230-143741, CAP-20261230-161554 | connected-analysis, post-ready, music-handle23 |
| `rhmi_onHmiEvent` | 005, CAP-20261230-143741, CAP-20261230-161554 | id5-events, imagedata-wire |
| `rhmi_ackActionEvent` | 005, CAP-20261230-143741, CAP-20261230-161554 | connected-analysis, post-ready |
| `rhmi_setData` | 005, CAP-20261230-143542, CAP-20261230-7T-* | all six partials (see coverage matrix) |
| `rhmi_setProperty` | 005, CAP-20261230-7T-* | connected-analysis, imagedata, post-ready |
| `rhmi_triggerEvent` | 005, CAP-20261230-143542, CAP-20261230-7T-* | connected-analysis, id5-events, post-ready |

## F20-NOT-CAPTURED (6) — no analogy fill

| Symbol | First-order classification | OSS / desk | Why NOT measured |
|--------|---------------------------|------------|------------------|
| `rhmi_create_version` | SOURCE-CODE-FACT (Etch exists) | iDriveLab decode only; AAIdrive no call | No jsonl method string in harvest |
| `rhmi_dispose` | SOURCE-CODE-FACT | AAIdrive teardown paths | Sessions end without harvested dispose RPC |
| `rhmi_getState` | SOURCE-CODE-FACT | iDriveLab decode only | Never emitted in corpus |
| `rhmi_setState` | SOURCE-CODE-FACT | iDriveLab **calls** in lab/APK | Documented absence in [f20-end-to-end-protocol-flow](https://github.com/MPunktBPunkt/iDriveLab/blob/main/docs/lab-results/f20-end-to-end-protocol-flow-20261230.md); HU state inferred via models/events only |
| `rhmi_removeActionEventHandler` | SOURCE-CODE-FACT | No product caller | Handlers registered; removal not exercised |
| `rhmi_removeHmiEventHandler` | SOURCE-CODE-FACT | No product caller | Same |

Field experiments: [RHMI-EXPERIMENTS.md](RHMI-EXPERIMENTS.md).