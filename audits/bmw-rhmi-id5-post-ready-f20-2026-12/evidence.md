# Evidence — bmw-rhmi-id5-post-ready-f20-2026-12

| ID | Record | Status |
| --- | --- | --- |
| EVID-IL-PIN-E0D1461 | iDriveLab `main` @ `e0d146190eff3a82de3439407e6368370681b2d2` (Basic 0.2.21.0 vc 73) | pass |
| EVID-IL-LAB-33-READY | `idrivelab/docs/lab-results/lab-results-20261224-f20-basic-0211-run33-ready.md` | pass |
| EVID-IL-LAB-34-READY | `idrivelab/docs/lab-results/lab-results-20261224-f20-basic-0212-run34-ready.md` | pass |
| EVID-IL-LAB-38-E22 | `idrivelab/docs/lab-results/lab-results-20261225-f20-basic-0215-run38-e22-toolbar.md` | pass |
| EVID-IL-LAB-41-BASIC-LAB | `idrivelab/docs/lab-results/lab-results-20261226-f20-basic-0216-field.md` §2 | pass |
| EVID-IL-LAB-42-FIELD | `idrivelab/docs/lab-results/lab-results-20261226-f20-basic-0216-field.md` §4 | pass |
| EVID-IL-MENU-LAB-GESAMT | `idrivelab/docs/lab-results/lab-results-20261226-idf5-menu-lab-gesamtbericht.md` | pass |
| EVID-IL-ID5-UI-DESC | `idrivelab/app-basic/src/main/assets/rhmi/id5/ui_description.xml` states 12/16 | pass |
| EVID-IL-CHANGELOG-MENU-LAB | `idrivelab/docs/basic/CHANGELOG.md` 0.2.17–0.2.21 | pass |
| EVID-IL-CODE-RHMI-REF-POLICY | `idrivelab/feature-rhmi/.../AmMenuClient.kt` + CHANGELOG 0.2.17 (`RhmiReferencePolicy`) | pass |
| EVID-IL-E22-RESEARCH | `idrivelab/docs/basic/E22-ACTION-RESEARCH.md` @ pin | pass |
| EVID-IL-LAB-39-CLARIFY | `idrivelab/docs/lab-results/lab-results-20261225-f20-basic-run39-einzeldruck-clarification.md` | pass |
| EVID-IL-RHMI-EVIDENCE | `idrivelab/docs/basic/RHMI-EVIDENCE.md` @ pin | pass |
| EVID-F20-24-BASIC-ID5-33 | `~/idrive-lab/inbox/basic-menu/run-1798126611359-33-b34577c0-befe-4098-967a-74b288b51722.json` | pass |
| EVID-F20-24-BASIC-ID5-34 | `~/idrive-lab/inbox/basic-menu/run-1798147329673-34-a2cfbb46-61df-428b-bb8c-772c066a9c10.json` | pass |
| EVID-F20-25-BASIC-ID5-38 | `~/idrive-lab/inbox/basic-menu/run-1798215646214-38-*.json` (6 exports, one session) | pass |
| EVID-F20-26-BASIC-ID5-41 | `~/idrive-lab/inbox/basic-menu/run-1798283880492-41-2efda14b-c713-4271-86cb-4f083d3a0427.json` | pass |
| EVID-F20-26-BASIC-ID5-42 | `~/idrive-lab/inbox/basic-menu/run-1798284689674-42-cc8a4f65-191e-42cc-9915-a6d1a93debb1.json` | pass |

## EVID-F20-26-BASIC-ID5-42 (Inbox spot-check 2026-12-26)

Source path on lab host (not vendored). Parsed `runs[0].timeline`:

- `version` **0.2.16.1**, `profile` **id5-spotify-basic-rhmi**, `launch` **F20**, `rhmiPhase` **READY**
- `observations.CONTROLS_WORK` **false** (matches lab report)
- TX `rhmi_setData` modelIds: **447, 445, 456, 455**
- RX `rhmi_onActionEvent` actionId counts: **238×1, 198×4, 239×2, 201×5, 240×2, 204×1**
- Eight TX `rhmi_ackActionEvent` for **238** and **198** only (DEBUG path in longer session; final export aligns with report)

## EVID-IL-ID5-UI-DESC

Desk parse @ `e0d1461`:

| hmiState | textModel | list model (primary) |
|----------|-----------|----------------------|
| **12** | 524 | 530 (queue) |
| **16** | 550 | 554 (browse) |

Gesamtbericht §3.2 maps „Durchsuchen“ to state **12** and „Warteschlange“ to state **12** — contradicts XML state **16** for browse (`C-ID5-POST-006`).