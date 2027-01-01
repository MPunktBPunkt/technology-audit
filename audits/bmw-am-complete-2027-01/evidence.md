# Evidence — A-2026-201

| ID | Artifact | Description |
|----|----------|-------------|
| EVID-AM-API-ETCH | [am-api-matrix.json](am-api-matrix.json) / Kit Etch | 9 AM symbols |
| EVID-BCA-AM-DOC | BCA `application-manager.md` @ 9e96ac6 | Map keys + sequence |
| EVID-AAI-AM-SYNC-REJECTED | AAIdrive `LabMusicDiagnostics.kt` @ 252342d8 | am_sync journal |
| EVID-F20-AM-JSONL | [idrivelab-f20-am-measured.json](idrivelab-f20-am-measured.json) | JSONL harvest |
| EVID-F20-HANDLE-TABLE | [f20-end-to-end-protocol-flow-20261230.md](https://github.com/MPunktBPunkt/iDriveLab/blob/0ab74b0/docs/lab-results/f20-end-to-end-protocol-flow-20261230.md) | AM vs RHMI handles |
| EVID-F20-15-IL-174135 | [A-2026-189](../f20-idfrivelab-post-sas-cds-2026-12/evidence.md) | iDriveLab AM register |

Regenerate F20 JSONL index:

```bash
# inline harvest from iDriveLab docs/examples — see bmw-cds-complete tools pattern
python3 -c "..."  # optional; committed JSON is point-in-time
```