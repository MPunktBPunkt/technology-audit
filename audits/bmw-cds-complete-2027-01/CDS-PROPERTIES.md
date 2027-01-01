# CDS property catalog

## Canonical machine-readable catalog

| Artifact | Location | Rows | Evidence |
|----------|----------|-----:|----------|
| iDriveLab merged F20 matrix | [docs/examples/cds-property-catalog.json](https://github.com/MPunktBPunkt/iDriveLab/blob/0ab74b0/docs/examples/cds-property-catalog.json) | **264** | Kit `CDSProperty` + F20 probe overlay |
| Audit snapshot columns | [cds-capability-matrix.json](cds-capability-matrix.json) | **264** | Generated 2027-01-01 |
| BCA HTML table | [BMWConnectedAnalysis/docs/cds.md](https://github.com/BimmerGestalt/BMWConnectedAnalysis/blob/9e96ac6/docs/cds.md) | **~120+** documented rows | SOURCE-DOCUMENTATION (subset of Kit list) |
| Gauge F40 scan | [Gauge-App docs/EntryNav2/CDS.md](https://github.com/MGD4096/Gauge-App-for-NBTEvo-and-EntryNav2/blob/9e23577/docs/EntryNav2/CDS.md) | **~263** names | SOURCE-DOCUMENTATION (different vehicle) |

**Regenerate Kit → iDriveLab:** `python3 scripts/sync-cds-catalog-from-kit.py` in iDriveLab.

## Catalog entry fields (iDriveLab schema)

Each property object includes:

| Field | Meaning |
|-------|---------|
| `propertyName` | Dotted CDS name (`driving.speedActual`) |
| `ident` | String ident sent on wire |
| `etchGet` / `etchSubscribe` | Always `cds_getPropertyAsync` / `cds_addPropertyChangedEventHandler` in catalog |
| `aaidriveCarInfoUi` | AAIdrive exposes in Car Information UI subtree |
| `measuredSource` | F20 session id or null |
| `measuredOutcome` | `RESPONSE` \| `OPEN` |
| `measuredClass` | `VALUE` \| `ERROR` \| `SENTINEL` \| `OPEN` |
| `measuredExample` | Redacted JSON sample |

## Domain distribution (264 Kit names)

From [catalog-domain-counts.json](catalog-domain-counts.json):

| Domain | Count |
|--------|------:|
| entertainment | 56 |
| driving | 42 |
| navigation | 30 |
| climate | 22 |
| communication | 21 |
| sensors | 21 |
| controls | 18 |
| vehicle | 16 |
| comfort | 13 |
| engine | 8 |
| hmi | 9 |
| api | 2 |
| others | ≤2 each |

## Thematic index (Fahrerprofil + lab)

Full catalog includes all domains; high-signal groups:

### Driving

`driving.acceleration`, `driving.acceleratorPedal`, `driving.averageConsumption`, `driving.averageSpeed`, `driving.gear`, `driving.mode`, `driving.odometer`, `driving.speedActual`, `driving.speedDisplayed`, …

### Engine

`engine.RPMSpeed`, `engine.temperature`, `engine.torque`, `engine.consumption`, `engine.info`, …

### Sensors

`sensors.fuel`, `sensors.temperatureExterior`, `sensors.temperatureInterior`, …

### Navigation

`navigation.GPSPosition`, `navigation.GPSExtendedInfo`, `navigation.currentPositionDetailedInfo`, …

### HMI

`hmi.graphicalContext`, `hmi.tts`, `hmi.type`, … — vehicle context for RHMI layout, not RHMI widgets.

## Desk-only vs F20-measured

| Class | Count | Meaning |
|-------|------:|---------|
| F20 wire **RESPONSE** | **181** | `measuredSource` set (incl. ERROR/SENTINEL) |
| F20 **VALUE** | **110** | `measuredClass=VALUE` → matrix `F20-MEASURED` |
| **OPEN** | **83** | No RESPONSE in merged matrix (not same as “property does not exist”) |

Early **31-name** F20 probe ([A-2026-189](../f20-idfrivelab-post-sas-cds-2026-12/README.md)) showed only **four** stable VALUE idents; expanded **264-name** sweep (**074424**) superseded cardinality for catalog coverage.