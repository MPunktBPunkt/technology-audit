# PROPERTY-INVENTORY

**Machine-readable:** [property-inventory.yaml](property-inventory.yaml)

47 RHMI component properties from `rhmi-resources.md` (`RhmiPropertyType`) — **SOURCE-DOCUMENTATION-FACT**.

## P0 semantics (also in A-2026-194)

| ID | Name | Documented meaning | F20 runtime test |
|----|------|--------------------|------------------|
| 1 | ENABLED | bool | UNKNOWN (override via `rhmi_setProperty`) |
| 2 | SELECTABLE | bool | UNKNOWN |
| 3 | VISIBLE | bool | UNKNOWN |
| 6 | LIST_COLUMNWIDTH | e.g. `57,100,*` | UNKNOWN |

Kit `RHMIProperty.PropertyId` corroborates ids 1/2/3/6 — **DESK-CORROBORATED**.

## Screen / terminal UI (mirror research)

Properties **11–16**, **48–50** (`TERMINALUI_*`, fullscreen, video viewport) — documented in BCA table — **SOURCE-DOCUMENTATION-FACT**. F20 mirror/stream: **UNKNOWN**; correlate AAIdrive VirtualDisplay path separately (**SOURCE-CODE-FACT**, not HU proof).

## List / layout

`LIST_HASIDCOLUMN`, `HMISTATE_TABLETYPE`, `ALIGNMENT`, `POSITION_X/Y` with `LAYOUTBAG` conditions — desk only unless mission tests layout bag on F20.