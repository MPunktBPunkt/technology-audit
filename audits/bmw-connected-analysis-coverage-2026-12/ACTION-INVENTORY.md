# ACTION-INVENTORY

**Machine-readable:** [action-inventory.yaml](action-inventory.yaml)

## DESCRIPTION action types (SOURCE-DOCUMENTATION-FACT)

| XML type | User intent | Documented phone flow |
|----------|-------------|------------------------|
| `raAction` | Direct callback | `rhmi_onActionEvent` → handler → optional `rhmi_ackActionEvent` |
| `combinedAction` | UI state change + callback | `onActionEvent(raAction id)` → **`rhmi_setData(targetModel, hmiStateId)`** → `rhmi_ackActionEvent` → HU shows state |
| `hmiAction` | Navigate via model or direct `target` | Same setData pattern; `target` skips int model |
| `linkAction` | `navigate` / `call` / `readout` | Fill `linkModel` / `raDataModel` → trigger `actionEvent` |

## Documented combined-action chain (not F20-measured as a whole)

```
HU user input
  → combinedAction
    → rhmi_onActionEvent (raAction id)
      → rhmi_setData(targetModel, desiredStateId)
        → rhmi_ackActionEvent
          → HU presents hmiState
```

Source: `rhmi-events.md` — **SOURCE-DOCUMENTATION-FACT**. F20 acceptance: **UNKNOWN** until E22 mission with DESCRIPTION-resolved IDs.

## LISTINDEX / selection

- RA arg `ACTION_PARAM_LISTINDEX` (id **1**) on list `selectAction`.
- Programmatic highlight: `focusEvent` + `rhmi_triggerEvent/HMIEvent` with params **0** (list component) and **41** (index).

## ACK parameters

`rhmi_ackActionEvent(handle, actionId, confirmId, success)` — Kit signature. AAIdrive often uses `confirmId=1` (**SOURCE-CODE-FACT**). Mapping `confirmId` ↔ DESCRIPTION: **UNKNOWN** on F20.