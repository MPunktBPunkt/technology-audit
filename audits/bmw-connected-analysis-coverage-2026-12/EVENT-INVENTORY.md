# EVENT-INVENTORY

**Machine-readable:** [event-inventory.yaml](event-inventory.yaml)

## Received HMI events (`rhmi_onHmiEvent`)

SOURCE-DOCUMENTATION-FACT from `docs/rhmi-events.md` (19 IDs):

| ID | Name | Example args | F20 |
|----|------|--------------|-----|
| 1 | FOCUS | `{4: False}` | UNKNOWN |
| 2 | REQUESTDATA | `{5: 0, 6: 1}` | UNKNOWN |
| 3 | APPLICATION_INIT | | UNKNOWN |
| 4 | INTEGRATION_ERROR | | UNKNOWN |
| 5 | AUDIOCHANNEL | | UNKNOWN |
| 6 | VIDEOCHANNEL | | UNKNOWN |
| 7 | SPLITSCREEN | | UNKNOWN |
| 8 | APPLICATION_RELEASE | | UNKNOWN |
| 9 | KEYCODE | | UNKNOWN |
| 10 | INTERNETCONNECTION | | UNKNOWN |
| 11 | **VISIBLE** | `{23: True}` | OPEN — wait signal (A-2026-194) |
| 12 | RESTORE_HMI | | UNKNOWN |
| 13 | RESTORE_AUDIO | | UNKNOWN |
| 14–19 | VIDEO_*, TUIMODE | | UNKNOWN |

## DESCRIPTION trigger events (`rhmi_triggerEvent`)

| XML type | Purpose | Typical args | F20 |
|----------|---------|--------------|-----|
| `actionEvent` | Fires `linkAction` (navigate/call) | `{0:null}` | UNKNOWN |
| `focusEvent` | Programmatic focus / **LISTINDEX** | `{0:[listId], 41:[index]}` | UNKNOWN |
| `multimediaInfoEvent` | IC title/artist (`textModel1/2`) | `{0:null}` | UNKNOWN (A-2026-195) |
| `notificationIconEvent` | Status icon (`imageIdModel`) | `{0:true}` | UNKNOWN |
| `popupEvent` | Show/hide `popupHmiState` | `{0:true/false}` | UNKNOWN |
| `statusbarEvent` | Now-playing app label | `{0:null}` | UNKNOWN |

Per-app **event IDs** are defined in each DESCRIPTION — not global constants.

## Event / action parameter IDs

37 parameters — see YAML (`event_parameters`). High-priority for field:

| ID | Name | Use |
|----|------|-----|
| 1 | ACTION_PARAM_LISTINDEX | List selection |
| 23 | HMIEVENT_PARAM_VISIBLE | Event 11 |
| 41 | HMIEVENT_PARAM_LISTINDEX | focusEvent list highlight |

## AV / Map / AM callbacks

Catalogued in [command-inventory.yaml](command-inventory.yaml) (`av_multimediaButtonEvent`, `map_onEvent`, `am_onAppEvent`).