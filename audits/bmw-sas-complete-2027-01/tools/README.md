# SAS complete audit tools

## Validate (portable)

```bash
python3 audits/bmw-sas-complete-2027-01/tools/validate_sas_matrix.py
```

Checks `sas-api-matrix.json` vs `etch-service-inventory.json` and **`pinned/BMWRemoting.sas.etch`** (5 `sas_*` methods, 0 events).

Optional: `IDRIVE_CONNECT_KIT_ETCH` → warn-only cross-check against live Kit.

## Regenerate matrix

```bash
python3 audits/bmw-sas-complete-2027-01/tools/build_sas_api_matrix.py
```