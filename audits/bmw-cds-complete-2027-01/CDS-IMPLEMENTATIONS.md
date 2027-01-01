# CDS implementations

## BimmerGestalt / BMWConnectedAnalysis

- **Path:** `/home/martin/projects/BMWConnectedAnalysis` @ `9e96ac644c75e4949ebecc253e433d028efb4a91`
- **Docs:** `docs/cds.md` — subscription recipe + ident table (partial vs Kit 264).
- **Code:** no Etch server; documentation only (**SOURCE-DOCUMENTATION**).
- **Coverage audit:** [A-2026-196](../bmw-connected-analysis-coverage-2026-12/README.md).

## IDriveConnectKit (Etch contract)

- **Path:** `/home/martin/projects/IDriveConnectKit/idriveconnectkit-etch/BMWRemoting.etch`
- **CDS methods:** 9 symbols including **write** pair ([CDS-API.md](CDS-API.md)).
- **CDSProperty.kt** — ident ↔ name master (**SOURCE-CODE**); iDriveLab catalog sync.

## AAIdrive

- **Path:** `/home/martin/projects/AAIdrive` @ `252342d8fed9fea259bf6f11db36367e09064aa7`
- **Connection:** `cds/CDSConnection.kt` — `cds_create`, subscribe + immediate `cds_getPropertyAsync` per property.
- **Property set:** full Kit enum via generated `CDS.*`; **44** flagged `aaidriveCarInfoUi` in iDriveLab catalog.
- **Car Information UI literals (grep `*.kt` dotted):** **28** in [aaidrive-property-hits.json](aaidrive-property-hits.json) (subset of full CDS usage).
- **Consumers:** `CDSMetrics.kt`, `CarInformationDiscovery`, gauges, climate, navigation widgets — all **read/subscribe**.
- **Write:** `cds_setProperty*` **NOT_FOUND** in AAIdrive tree.

### AAIdrive pattern (representative)

```kotlin
// CDSConnection.kt — subscribe then prime read
cds_addPropertyChangedEventHandler(_cdsHandle, ident, propertyName, intervalLimit)
cds_getPropertyAsync(_cdsHandle, ident, propertyName)
```

## MGD4096 Gauge App (EntryNav2)

- **Path:** `/home/martin/projects/Gauge-App-for-NBTEvo-and-EntryNav2` @ `9e2357759ef872c4cb2ffbdfe1e541e4f84ecdbf`
- **Docs:** `docs/EntryNav2/CDS.md` — F40 measured rates + JSON shapes.
- **Code:** `src/cds_values.hpp` maps gauge slots → `engine.RPMSpeed`, `driving.speedActual`, `engine.torque`, `driving.acceleration`, etc.
- **Evidence:** SOURCE-DOCUMENTATION + SOURCE-CODE; **not** F20-NBT-Evo lab car.

## iDriveLab

- **Catalog / matrix:** `docs/examples/cds-property-catalog.json` @ `0ab74b0`
- **Wire:** protocol layer decodes `cds_create`, `cds_getPropertyAsync`, `cds_addPropertyChangedEventHandler`, `cds_onPropertyChangedEvent`, `cds_getVersion` — **no** `cds_setProperty*`.
- **Runtime:** `CdsClient` / subscriptions for dashboard + Expert register reads.
- **Normalization:**
  - [CarTelemetry.kt](https://github.com/MPunktBPunkt/iDriveLab/blob/0ab74b0/feature-cds/src/main/kotlin/lab/idrive/feature/cds/CarTelemetry.kt) — core dashboard fields.
  - [VehicleDataSnapshot.kt](https://github.com/MPunktBPunkt/iDriveLab/blob/0ab74b0/feature-cds/src/main/kotlin/lab/idrive/feature/cds/vehicle/VehicleDataSnapshot.kt) — Fahrerprofil extensions.
- **Docs:** `docs/DEVELOPER-CDS.md`, `docs/basic/` Fahrerprofil reviews.

## iDriveSim

- **Catalog import:** `scripts/import_idrivelab_cds_catalog.py` → `fixtures/bmw/f20-hs/cds_property_idents.json` (**264** idents).
- **Behavior:** `EtchSasStub` — synthetic push, F20 field profile, or **replay** (`IDRIVESIM_CDS_REPLAY=075256|080626`).
- **Policy:** Desk-only OPEN properties must not be promoted to F20 simulator defaults without measurement ([F20-FIELD-PARITY](https://github.com/MPunktBPunkt/iDriveSim/blob/main/docs/F20-FIELD-PARITY.md)).
- **Alignment:** All **264** catalog names present in sim ident map; VALUE behavior only for replayed / scripted subset.

## IDriveConnectAddons / other

No additional CDS **implementations** audited in this pass beyond Gauge + AAIdrive + iDriveLab. Spitler references remain in [A-2026-196](../bmw-connected-analysis-coverage-2026-12/README.md) command inventory.