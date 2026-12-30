# Documents to update after A-2026-198 (not changed in this mission)

| File | Section | Finding | Why update | Evidence | Replaces/corrects |
|------|---------|---------|------------|----------|-------------------|
| `idrivelab/docs/basic/RHMI-LIST-MECHANICS.md` | 570 / State 18 | F20 sparse 570 wire; State24 ≠ State18 | Avoid State24 transfer | 161554, Id5DescriptionCatalog | “570 in State24 field” implications |
| `idrivelab/docs/basic/capability-map.yaml` | `aaidrive.mirror.frame.transport` | LOGGER capable; transport still UNKNOWN | Notes should cite 161554 | 161554, 161427 | “logger gap only” wording |
| `idrivelab/docs/basic/capability-map.yaml` | `debug.rhmi_set_property` | RPC exists in debug router | Status vs F20 effect | RhmiDebugCommandRouter | “RPC missing” |
| `idrivelab/docs/basic/PIDRIVE-CAPABILITY-LAB.md` | set_property | Align with FACT RPC | Consistency | C-F20-DEEP-013 | outdated gap claim |
| `idrivelab/docs/lab-results/lab-results-20261230-aaidrive-screen-mirror-logging-audit.md` | §18–20 | P0 test partially satisfied for music binary | Cross-link deep audit | A-2026-198 | — |
| `idrivelab/docs/DEVELOPER-*.md` | App split | Basic vs labdbg evidence paths | Prevent conflation | C-F20-DEEP-001 | — |
| `technology-audit` A-2026-197 open questions | RQ-MIRROR | 161427 reaffirms frame gap | Already partially in SOURCES | 161427 | — |

No README or CHANGELOG edits were made during A-2026-198 per mission rules.