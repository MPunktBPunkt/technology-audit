# AM and Connected-App menu

## What AM proves vs infers

| Observation | Grade |
|-------------|-------|
| `am_registerApp` includes title, icon, section, weight | SOURCE-DOCUMENTATION + F20-MEASURED |
| Successful `_result_am_registerApp` correlates with tile appearing | HUMAN-OBSERVED (iDriveLab) + INFERENCE |
| AM alone renders RHMI widgets | **REJECTED** |
| Model 515 / media session list equals AM registry | **INFERENCE** — Spotify counterexample ([f20-end-to-end-protocol-flow-20261230](https://github.com/MPunktBPunkt/iDriveLab/blob/0ab74b0/docs/lab-results/f20-end-to-end-protocol-flow-20261230.md)) |

## B3 field baseline (pre-iDriveLab)

[A-2026-191](../bmw-am-bootstrap-field-2026-11-21/README.md): exactly **five** `am_registerApp` tiles (Google, Alexa, Bluetooth, YouTube, Screen Mirroring) — **FIELD FACT**. Spotify **not** registered via AM — **REJECTED**.

## CDS `hmi.graphicalContext`

Parallel HU context channel (**CDS**, not AM):

| Property | Role | vs AM |
|----------|------|-------|
| `hmi.graphicalContext` | JSON with `visibleContext`, `menuTitle`, `appType`, … | Describes **which HU shell** is active; does not register apps |

Screen Mirror desk review cites contexts such as `visibleContext=50062`, `menuTitle="Screen Mirroring"`, `appType=4` — **F20-MEASURED** in combined sessions ([A-2026-199](../idriveconnectaddons-screenmirror-desk-2026-12/README.md), [A-2026-200](../bmw-cds-complete-2027-01/README.md)).

**Separation:**

```text
am_registerApp  → adds/updates phone-owned Connected tile
hmi.graphicalContext → reports current HU graphical/menu context (vehicle/HMI state)
```

Correlating both in one drive answers **EXP-AM-MENU** ([AM-EXPERIMENTS.md](AM-EXPERIMENTS.md)).