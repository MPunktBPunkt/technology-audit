# Evidence — A-2026-200

## Artifacts in this directory

| ID | File | Description |
|----|------|-------------|
| EVID-CDS-CATALOG-264 | [inventory-stats.json](inventory-stats.json) | Counts + Etch symbol lists |
| EVID-CDS-F20-WIRE-181 | [idrivelab-f20-measured-properties.json](idrivelab-f20-measured-properties.json) | All RESPONSE rows (incl. ERROR/SENTINEL); wire list |
| EVID-CDS-F20-VALUE-110 | [cds-capability-matrix.json](cds-capability-matrix.json) `summary.f20_value_measured` | Rows with `f20: F20-MEASURED` |
| EVID-CDS-CAP-MATRIX | [cds-capability-matrix.json](cds-capability-matrix.json) | 264-row cross-layer matrix |
| EVID-CDS-FAHRERPROFIL | [fahrerprofil-cds-rows.json](fahrerprofil-cds-rows.json) | Fahrerprofil-critical subset |
| EVID-AAI-CDS-GREP | [aaidrive-property-hits.json](aaidrive-property-hits.json) | AAIdrive UI literal set (28) |
| EVID-CDS-API-ETCH | [CDS-API.md](CDS-API.md) | Method table citing Kit Etch |
| EVID-IL-CARTELEMETRY | iDriveLab `CarTelemetry.kt` @ `0ab74b0` | Field mapping source |
| EVID-SIM-CDS-IDENTS | iDriveSim `fixtures/bmw/f20-hs/cds_property_idents.json` | Sim ident map |

## Upstream pins

See [CDS-SOURCES.md](CDS-SOURCES.md).

## Field bytes

No new capture files committed. F20 proof cites existing iDriveLab sessions (**074424**, **080626**, **075256**, **080345**) via catalog `measuredSource` fields and [A-2026-189](../f20-idfrivelab-post-sas-cds-2026-12/README.md).

## Regenerate

```bash
python3 /home/martin/projects/technology-audit/audits/bmw-cds-complete-2027-01/tools/generate_cds_capability_matrix.py
```

Requires local iDriveLab checkout with `docs/examples/cds-property-catalog.json`.