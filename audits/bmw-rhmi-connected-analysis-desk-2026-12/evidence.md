# A-2026-194 — Evidence

## Primary documentation (cloned 2026-12-29)

| File | URL |
|------|-----|
| `docs/rhmi-events.md` | https://github.com/BimmerGestalt/BMWConnectedAnalysis/blob/main/docs/rhmi-events.md |
| `docs/rhmi-resources.md` | https://github.com/BimmerGestalt/BMWConnectedAnalysis/blob/main/docs/rhmi-resources.md |

Audit method: read `rhmi-events.md` (actions, HMI events, parameter tables) and `rhmi-resources.md` (audioHmiState models, component properties, playListModel row layout). Cross-check property enum against IDriveConnectKit `RHMIProperty.PropertyId` on research host.

## AAIdrive corroboration (SOURCE-CODE-FACT, not primary for this audit)

| Topic | Path on research host |
|-------|------------------------|
| CustomActions list layout + LIST_COLUMNWIDTH | `~/projects/AAIdrive/.../CustomActionsView.kt` |
| AppSwitcher FocusEvent 41 + targetModel on action | `~/projects/AAIdrive/.../AppSwitcherView.kt` |
| Toolbar targetModel wiring | `~/projects/AAIdrive/.../PlaybackView.kt` |
| fits() state claiming | `~/projects/AAIdrive/.../music/MusicApp.kt` |

## iDriveLab DESCRIPTION + field inbox

| Item | Location |
|------|----------|
| Model 570 @ hmiState 18 | `iDriveLab/app-basic/src/main/assets/rhmi/id5/ui_description.xml` |
| 28.12 list experiment commands | `~/idrive-lab/inbox/basic-debug-probes/experiment-EXP-STATE24-LIST-DESCRIPTIONS/commands.jsonl` |
| Trace during list writes | `…/rhmi-trace.jsonl` (FOCUS componentId=24) |
| Field narrative + §11a epistemics | `iDriveLab/docs/lab-results/lab-results-20261228-f20-basic-state24-menu-lab-field.md` |

## Normative digest in iDriveLab (this audit’s consumer-facing output)

`docs/basic/RHMI-PROTOCOL-REFERENCES.md` — links back to this audit and BMWConnectedAnalysis.

## Explicit non-claims

- No assertion that F20 always enforces strict state/model binding at runtime (OPEN; 28.12. trace is ambiguous for 570).
- No assertion that ack alone never works without setData on F20 (OPEN; documentation describes intended paradigm).