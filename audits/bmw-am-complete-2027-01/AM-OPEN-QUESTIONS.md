# AM open questions

## P0 (project blocking)

1. **Required AM sequence on F20** — Is `am_addAppEventHandler` always required before first `am_registerApp`? (**PARTIAL** F20; full lifecycle capture missing.)
2. **`am_sync` obligatorisch?** — **REJECTED** (not Etch). Replace with: when must **`am_registerApp` repeat**?
3. **How exactly does `am_registerApp` create visible tile?** — **INFERENCE** + HUMAN-OBSERVED; need EXP-AM-MENU correlating CDS `hmi.graphicalContext`.
4. **Events on open** — Which `am_onAppEvent` payloads appear for `lab.idrive.basic`? **UNKNOWN** (sparse captures).
5. **AM → RHMI coupling** — Proven only via shared `appId` (**SOURCE-DOCUMENTATION**); tap→`rhmi_create` timing **UNKNOWN**.
6. **Multiple entries per app** — Can `lab.idrive.basic` expose **two** tiles (Menü + Vollbild)? **UNKNOWN**.
7. **Screen Mirror second entry under Basic identity** — **UNKNOWN**; proven pattern is **separate addon appId**.

## P1

- `appType` / graphicalContext semantics vs AM section keys
- Menu ordering (`weight`) live updates
- Icon/title change without new `appId`
- Reconnect: must AM re-register?
- Duplicate `am_registerApp` same `appId`
- Multiple apps visible while one RHMI session active

## P2

- `am_show*` hint RPCs — used on any production app?
- Undocumented `AMEvent` values in OEM builds
- OEM-only AM map keys beyond 123