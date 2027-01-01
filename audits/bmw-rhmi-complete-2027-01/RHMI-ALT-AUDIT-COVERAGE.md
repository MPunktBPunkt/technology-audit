# Partial-audit coverage — 13 F20-measured symbols

Rows list **which of the six Dec 2026 RHMI partial audits** independently document wire or strong field evidence for each **inventory-measured** Etch symbol. Empty partial-audit cells mean the symbol does not appear as a focus item there (not a denial of F20 presence).

| Symbol | connected-analysis | id5-events-entic | post-ready-f20 | imagedata-wire | music-handle23 | resource-pkg | Notes |
|--------|:---:|:---:|:---:|:---:|:---:|:---:|-------|
| `rhmi_getCapabilities` | | | | | | ✓ | Capabilities + resource index |
| `rhmi_create` | | | ✓ | ✓ | | ✓ | Bootstrap handles |
| `rhmi_initialize` | | | ✓ | | | ✓ | READY gate |
| `rhmi_checkResource` | | | | | | ✓ | Primary audit |
| `rhmi_setResource` | | | | ✓ | | ✓ | Upload + IMAGEDB |
| `rhmi_addActionEventHandler` | | | ✓ | | | ✓ | actionId wiring |
| `rhmi_addHmiEventHandler` | ✓ | ✓ | ✓ | | | | HU event registration |
| `rhmi_onActionEvent` | ✓ | | ✓ | | ✓ | | Toolbar / list actions |
| `rhmi_onHmiEvent` | | ✓ | | ✓ | | | Focus / status paths |
| `rhmi_ackActionEvent` | ✓ | | ✓ | | | | combinedAction pattern |
| `rhmi_setData` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Broadest overlap |
| `rhmi_setProperty` | ✓ | | ✓ | ✓ | | | ENABLED/VISIBLE overrides |
| `rhmi_triggerEvent` | ✓ | ✓ | ✓ | | | | Focus / entic |

## Six symbols with no partial-audit F20 narrative

These match **A-2026-202** `methodEvidence` omission — documented as SOURCE-CODE-FACT or OSS-only in [RHMI-F20-EVIDENCE.md](RHMI-F20-EVIDENCE.md):

- `rhmi_create_version`
- `rhmi_dispose`
- `rhmi_getState`
- `rhmi_setState` (desk claims in connected/post-ready **without** matching jsonl method string)
- `rhmi_removeActionEventHandler`
- `rhmi_removeHmiEventHandler`