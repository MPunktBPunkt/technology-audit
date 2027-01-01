# API reference pointer

Normative definition: **IDriveConnectKit** `idriveconnectkit-etch/BMWRemoting.etch` @ commit `95492b06d43c06c7b7f322001c4dc636c2cecf28`.

This audit does **not** duplicate full signatures. Use:

| Artifact | Content |
|----------|---------|
| [etch-api-matrix.json](etch-api-matrix.json) | All **66** symbols with direction, signature, evidence flags |
| [etch-service-inventory.json](etch-service-inventory.json) | **8** prefix-grouped services |
| BCA `docs/protocol-etch.md` | Narrative Etch / BCL |
| [A-2026-196](../bmw-connected-analysis-coverage-2026-12/command-inventory.yaml) | Prior cross-domain command YAML |

Regenerate after Kit pin change:

```bash
python3 audits/bmw-etch-service-inventory-2027-01/tools/build_etch_inventory.py
python3 audits/bmw-etch-service-inventory-2027-01/tools/validate_inventory.py
```