# AM ↔ RHMI relation

## Responsibility table

| Function | AM | RHMI |
|----------|----|------|
| Connected-App menu tile | **✓** `am_registerApp` | — |
| App registration (protocol sense) | **✓** AM `appId` | **✓** `rhmi_create` metadata id |
| App lifecycle (deferred load) | **✓** placeholder + event | **✓** full UI session |
| App events (launch) | **✓** `am_onAppEvent` | **✓** HMI/action events |
| UI state / models | — | **✓** `rhmi_setData`, properties |
| `setData` / `triggerEvent` / `setState` | **❌** | **✓** |
| Resource loading (DESCRIPTION/IMAGEDB) | **❌** | **✓** |
| Menu launch trigger | **✓** event to phone | **INFERENCE** phone opens RHMI |

## Handle namespaces

| Question | Answer | Evidence |
|----------|--------|----------|
| `am_create` returns handle? | yes | F20-MEASURED |
| Used as `rhmi_create` handle? | **no** | REJECTED — F20 captures (RHMI 24/26 vs AM 1/10/12) |
| Same integer by coincidence? | possible | **INFERENCE forbidden** per audit rules |
| Multiple AM handles per phone | yes | F20-MEASURED (AAIdrive modules) |
| Multiple RHMI handles | yes | F20-MEASURED |

Coupling rule (**SOURCE-DOCUMENTATION**): **`appId` string** should match between `am_registerApp` and RHMI metadata — not handle equality.

## Chains

### Proven pieces

```text
am_registerApp(appId=X)     F20-MEASURED
rhmi_create(meta.id=X)      F20-MEASURED (separate frames)
appId match                 SOURCE-DOCUMENTATION
```

### Inference (needs experiment)

```text
am_onAppEvent → rhmi_create
```

AAIdrive and Addons do this in **SOURCE-CODE**; contiguous F20 capture from tap → first `rhmi_create` is **sparse**.

## AM vs CDS vs RHMI (summary)

| Layer | Purpose | F20 measured (this audit) |
|-------|---------|---------------------------|
| AM | Menu + launch | partial |
| CDS | Vehicle + HMI context JSON | yes (A-2026-200) |
| RHMI | UI protocol | yes (A-2026-198) |