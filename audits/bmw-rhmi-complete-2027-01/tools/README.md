# RHMI complete audit tools

## Validate (portable — no local Kit checkout)

```bash
python3 audits/bmw-rhmi-complete-2027-01/tools/validate_rhmi_matrix.py
```

Checks `rhmi-api-matrix.json` against repo **`etch-service-inventory.json`** (same pattern as INFO/MAP/VER) and against the vendored excerpt **`pinned/BMWRemoting.rhmi.etch`** (19 active `rhmi_*` signatures @ Kit `95492b06`).

Optional: if `IDRIVE_CONNECT_KIT_ETCH=/path/to/BMWRemoting.etch` is set (or Martin’s default path exists), a **warning-only** cross-check runs against live Kit.

## Regenerate matrix

```bash
python3 audits/bmw-rhmi-complete-2027-01/tools/build_rhmi_api_matrix.py
```

Uses `pinned/BMWRemoting.rhmi.etch` by default. Override with `IDRIVE_CONNECT_KIT_ETCH` when refreshing from a full Kit tree.

After Etch IDL changes: update the pinned excerpt, re-run build + validate, and align [A-2026-202](../bmw-etch-service-inventory-2027-01/) inventory if needed.