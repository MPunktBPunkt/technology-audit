# F20 CDS wire evidence

Evidence tags: **F20-MEASURED** requires iDriveLab session + `measuredOutcome=RESPONSE` + catalog `measuredClass=VALUE` (business payload). **F20-ERROR-RESPONSE** / **F20-SENTINEL** are wire-proven but not VALUE. **WIRE-MEASURED** applies to decode / subscribe mechanics without per-property proof.

## Sessions referenced

| Session id | App / context | CDS finding | Citation |
|------------|---------------|-------------|----------|
| **20261215** post-SAS | iDriveLab early authenticated | Subscribe ~1 s; 4× stable VALUE in 31-name probe | [A-2026-189](../f20-idfrivelab-post-sas-cds-2026-12/README.md) |
| **074424** | iDriveLab 0.4.10 | **167** distinct RESPONSE on sequential `cds_getPropertyAsync` over 264 catalog | [lab-results-20261217](https://github.com/MPunktBPunkt/iDriveLab/blob/main/docs/lab-results/lab-results-20261217-f20-idrivelab-0410-cds-rhmi-tab.md) |
| **075256** | iDriveLab + RHMI lab | CDS + RHMI combined; replay source for iDriveSim | [iDriveSim FIELD-CDS](https://github.com/MPunktBPunkt/iDriveSim/blob/main/docs/F20-FIELD-PARITY.md) |
| **080626** | iDriveLab | CDS subscribe traffic; handle **9** in parity notes | same |
| **080345** | iDriveLab RHMI minimal | RHMI blocked paths; CDS still in combined captures | A-2026-189 update |

Merged wire list: [idrivelab-f20-measured-properties.json](idrivelab-f20-measured-properties.json) (**181** RESPONSE rows). Trusted data count: **110** VALUE → `f20: F20-MEASURED` in [cds-capability-matrix.json](cds-capability-matrix.json).

## Outcome classes (iDriveLab)

| Class | Meaning | Matrix `f20` grade |
|-------|---------|-------------------|
| `VALUE` | JSON payload with business fields | **F20-MEASURED** |
| `ERROR` | JSON `error` key (e.g. 400/401) | **F20-ERROR-RESPONSE** |
| `SENTINEL` | Known placeholder pattern | **F20-SENTINEL** |
| `EMPTY` | Empty / no fields | **F20-EMPTY-RESPONSE** |
| `OPEN` | No RESPONSE in matrix | **OPEN** |

## Fahrerprofil-critical F20 status

From [fahrerprofil-cds-rows.json](fahrerprofil-cds-rows.json):

| Property | Ident | F20 RESPONSE | CarTelemetry |
|----------|------:|:---:|:---:|
| `driving.speedActual` | 42 | YES | yes |
| `engine.RPMSpeed` | 50 | YES | yes |
| `driving.gear` | 37 | YES | yes |
| `sensors.fuel` | 71 | YES | yes |
| `driving.averageConsumption` | 30 | YES | yes |
| `driving.acceleration` | 28 | YES | yes |
| `engine.torque` | 53 | YES | yes |
| `navigation.GPSPosition` | 62 | YES | yes |
| `driving.odometer` | 39 | YES | yes |
| `engine.temperature` | 52 | YES | yes (snapshot) |
| `driving.acceleratorPedal` | 29 | YES | yes (snapshot) |
| `driving.averageSpeed` | 31 | YES | yes (snapshot) |
| `driving.mode` | 45 | YES | yes (snapshot) |
| `engine.consumption` | 46 | YES | yes |
| `driving.speedDisplayed` | 43 | **NO** | yes (snapshot; desk mapping only) |

## Search patterns in captures

When mining inbox / `cds.jsonl`, use:

- `cds_getPropertyAsync`, `cds_addPropertyChangedEventHandler`, `cds_onPropertyChangedEvent`
- `ident`, `propertyName`, `propertyValue`
- property dotted names (not only substring `CDS`)

## What is **not** F20 evidence

| Observation | Grade |
|-------------|-------|
| Property listed in BCA `cds.md` | SOURCE-DOCUMENTATION |
| Property in Kit / AAIdrive `CDSProperty.kt` | SOURCE-CODE |
| CarTelemetry field populated in sim | LAB-MEASURED / SIM |
| RHMI model shows speed | INFERENCE (display ≠ CDS source) |