# AM lifecycle model

Each transition lists evidence grade. **INFERENCE** edges are plausible but not wire-proven as a single mandatory chain on F20.

```text
[SAS authorized session]     FACT (A-2026-186/187) — not part of AM API
        │
        ▼
   am_create                  F20-MEASURED | SOURCE-CODE
        │
        ▼
   AM handle (int)             F20-MEASURED — domain-local, not RHMI handle
        │
        ├── am_addAppEventHandler   F20-MEASURED
        │
        ├── am_registerApp (×N)     F20-MEASURED — each tile / update
        │
        ▼
   Tile visible in HU menu    HUMAN-OBSERVED + INFERENCE from register success
        │
        │ user selects tile
        ▼
   am_onAppEvent               F20-MEASURED (few frames) | SOURCE-DOCUMENTATION
        │
        ├── am_showLoadingHint*     SOURCE-CODE only (* not F20 captured)
        │
        ├── rhmi_create / initialize  F20-MEASURED (separate audit) — INFERENCE link via shared appId
        │
        ├── am_registerApp (reset tile)  SOURCE-DOCUMENTATION
        │
        ▼
   am_dispose / remove handler   F20-MEASURED (AAIdrive 005 teardown)
```

## Ordering (BCA vs measured)

| Step | BCA | AAIdrive `AMAppList` | iDriveLab `AmMenuClient` | F20 |
|------|-----|----------------------|--------------------------|-----|
| create | required | yes | yes | yes |
| addAppEventHandler | required | yes | yes | yes |
| registerApp | required | yes | yes | yes |
| rhmi bootstrap | on user event | yes | optional profile | partial |
| dispose | undocumented | yes | on cancel | yes (005) |

## Capture caveat

Many F20 `capture.jsonl` files **begin mid-session** (after SAS and sometimes after AM registration). Missing `am_create` in a window means **F20-NOT-CAPTURED** for that interval, not proof the step was skipped.

Reference: [f20-end-to-end-protocol-flow-20261230.md](https://github.com/MPunktBPunkt/iDriveLab/blob/0ab74b0/docs/lab-results/f20-end-to-end-protocol-flow-20261230.md).