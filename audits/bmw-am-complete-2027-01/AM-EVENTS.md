# AM events

## Callback: `am_onAppEvent`

| Field | Type | Notes | Evidence |
|-------|------|-------|----------|
| handle | int | AM session handle | SOURCE-CODE |
| ident | string | From `am_addAppEventHandler` | SOURCE-DOCUMENTATION |
| appId | string | Matches `am_registerApp` | SOURCE-DOCUMENTATION |
| event | `AMEvent` enum | See below | SOURCE-CODE |

Kit `BMWRemoting.etch` declares:

```etch
enum AMEvent (AM_APP_START);
```

**Implication:** Only **`AM_APP_START`** is in the Etch contract. Other lifecycle verbs (close/focus/menu) are **not** documented in Kit/BCA — treat as **UNKNOWN** unless found in generated stubs elsewhere.

## AM Event matrix

| Event | Direction | Parameters | Meaning | Source | F20 |
|-------|-----------|------------|---------|--------|-----|
| `AM_APP_START` | HU→App | handle, ident, appId, enum | User launched Connected tile | DOC+CODE | **MEASURED** (3 frames in AAIdrive capture corpus) |

AAIdrive handlers (examples): `NotificationApp`, `CarInfoApp`, `MusicApp`, `AssistantApp`, Screen Mirror `CarApp` — all branch on `AM_APP_START` to start RHMI / AV work (**SOURCE-CODE**).

## Post-event behavior (BCA)

After launch, tile shows loading animation until:

- RHMI app with **matching appId** is ready, **or**
- another `am_registerApp` with same `appId` resets tile

Evidence: SOURCE-DOCUMENTATION — F20 timing **UNKNOWN**.

## RHMI events (not AM)

`rhmi_onHmiEvent`, `rhmi_onActionEvent`, focus/state — **RHMI layer** ([AM-RHMI-RELATION.md](AM-RHMI-RELATION.md)).