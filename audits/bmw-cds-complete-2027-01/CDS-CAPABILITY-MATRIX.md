# CDS capability matrix

Full **264** rows: [cds-capability-matrix.json](cds-capability-matrix.json).

Column grades: `DOCUMENTED`, `IMPLEMENTED`, `F20-MEASURED` (VALUE only), `F20-ERROR-RESPONSE`, `F20-SENTINEL`, `OPEN`, `NOT_FOUND`, `UNKNOWN`.

## CarTelemetry ↔ CDS

| CarTelemetry field | CDS property | Ident | F20 |
|--------------------|--------------|------|-----|
| rpm | `engine.RPMSpeed` | 50 | YES |
| speedKmh | `driving.speedActual` | 42 | YES |
| gearCode | `driving.gear` | 37 | YES |
| torqueNm | `engine.torque` | 53 | YES |
| accelLong/Lat | `driving.acceleration` | 28 | YES |
| odometerKm | `driving.odometer` | 39 | YES |
| gpsLat/Lon | `navigation.GPSPosition` | 62 | YES |
| tankLiters / rangeKm | `sensors.fuel` | 71 | YES |
| consumption1/2 L100 | `driving.averageConsumption` | 30 | YES |
| consumptionRaw | `engine.consumption` | 46 | YES |

### VehicleDataSnapshot (not in CarTelemetry core)

| Snapshot field | CDS property | Ident | F20 |
|----------------|--------------|------|-----|
| driving.speedDisplayed | `driving.speedDisplayed` | 43 | NO |
| driving.averageSpeed | `driving.averageSpeed` | 31 | YES |
| driving.mode | `driving.mode` | 45 | YES |
| driving.acceleratorPedal | `driving.acceleratorPedal` | 29 | YES |
| engine.temperature | `engine.temperature` | 52 | YES |

## Fahrerprofil matrix

| UI / use | CDS | Ident | F20 | CarTelemetry | iDriveSim |
|----------|-----|------|-----|----------------|-----------|
| Dashboard speed | `driving.speedActual` | 42 | YES | yes | F20_FIELD_CATALOG |
| Dashboard RPM | `engine.RPMSpeed` | 50 | YES | yes | F20_FIELD_CATALOG |
| Dashboard gear | `driving.gear` | 37 | YES | yes | F20_FIELD_CATALOG |
| Dashboard tank | `sensors.fuel` | 71 | YES | yes | F20_FIELD_CATALOG |
| Dashboard range | `sensors.fuel` | 71 | YES | yes | F20_FIELD_CATALOG |
| Consumption 1/2 | `driving.averageConsumption` | 30 | YES | yes | F20_FIELD_CATALOG |
| G-meter | `driving.acceleration` | 28 | YES | yes | F20_FIELD_CATALOG |
| Diagnose torque | `engine.torque` | 53 | YES | yes | F20_FIELD_CATALOG |
| Diagnose GPS | `navigation.GPSPosition` | 62 | YES | yes | F20_FIELD_CATALOG |
| Extended temps | `engine.temperature` | 52 | YES | yes | F20_FIELD_CATALOG |
| Planned avg speed | `driving.averageSpeed` | 31 | YES | yes | F20_FIELD_CATALOG |
| Planned driving mode | `driving.mode` | 45 | YES | yes | F20_FIELD_CATALOG |
| Displayed speed (gap) | `driving.speedDisplayed` | 43 | NO | yes | F20_FIELD_CATALOG |

## Summary counts

| Layer | Count |
|-------|------:|
| Catalog properties | 264 |
| F20 wire RESPONSE | 181 |
| F20-MEASURED (VALUE) | 110 |
| F20-ERROR-RESPONSE | 36 |
| F20-SENTINEL / EMPTY | 35 |
| OPEN on F20 matrix | 83 |
| AAIdrive CarInfo UI | 44 |
| CarTelemetry mapped | 15 |
| Fahrerprofil CDS-backed | 15 |

## Sample rows (driving domain)

| Ident | Property | F20 | AAIdrive | CarTelemetry |
|------:|----------|-----|----------|----------------|
| 28 | `driving.acceleration` | F20-MEASURED | NOT_FOUND | accelLong/Lat |
| 29 | `driving.acceleratorPedal` | F20-MEASURED | NOT_FOUND | acceleratorPedalPercent |
| 30 | `driving.averageConsumption` | F20-MEASURED | IMPLEMENTED | consumption1/2 L100 |
| 31 | `driving.averageSpeed` | F20-MEASURED | IMPLEMENTED | averageSpeedKmh |
| 32 | `driving.brakeContact` | F20-MEASURED | NOT_FOUND | NOT_FOUND |
| 34 | `driving.clutchPedal` | F20-MEASURED | NOT_FOUND | NOT_FOUND |
| 35 | `driving.DSCActive` | OPEN | NOT_FOUND | NOT_FOUND |
| 36 | `driving.ecoTip` | OPEN | NOT_FOUND | NOT_FOUND |
| 37 | `driving.gear` | F20-MEASURED | IMPLEMENTED | gearCode |
| 38 | `driving.keyPosition` | F20-MEASURED | NOT_FOUND | NOT_FOUND |
| 39 | `driving.odometer` | F20-MEASURED | IMPLEMENTED | odometerKm |
| 40 | `driving.parkingBrake` | F20-MEASURED | IMPLEMENTED | NOT_FOUND |
