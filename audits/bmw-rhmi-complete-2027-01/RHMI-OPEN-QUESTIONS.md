# RHMI open questions (prioritized)

## P0 — blocks lifecycle / parity claims

| ID | Question | Depends on |
|----|----------|------------|
| OQ-RHMI-001 | Does F20 HU accept **`rhmi_setState`** when issued after READY (vs model-only navigation)? | [EXP-RHMI-SETSTATE](RHMI-EXPERIMENTS.md) |
| OQ-RHMI-002 | Is **`rhmi_dispose`** required for clean AM/RHMI handle reuse on long trips? | [EXP-RHMI-DISPOSE](RHMI-EXPERIMENTS.md) |
| OQ-RHMI-003 | Does **`rhmi_getState`** return the active `hmiState` or a different namespace? | [EXP-RHMI-GETSTATE](RHMI-EXPERIMENTS.md) |

## P1 — product / certification path

| ID | Question | Notes |
|----|----------|-------|
| OQ-RHMI-004 | When is **`rhmi_create_version`** required vs plain **`rhmi_create`**? | No OSS caller; version struct in Etch |
| OQ-RHMI-005 | Full property ID harvest beyond 1/2/3/6/9/10/20/21 on F20 | Extend [RHMI-PROPERTIES.md](RHMI-PROPERTIES.md) |

## P2 — hygiene

| ID | Question | Notes |
|----|----------|-------|
| OQ-RHMI-006 | Are **`rhmi_remove*EventHandler`** ever needed if handlers are session-scoped? | No AAIdrive/iDriveLab usage — low priority |
| OQ-RHMI-007 | Cross-session dedupe of IMAGEDB hits vs `checkResource` true | See resource-pkg altaudit (closed interpretations referenced only) |