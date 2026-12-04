# Evidence — A-2026-144

| ID | What | Status | Where |
|----|------|--------|-------|
| `EVID-144-CSI5` | First `RF.CSI.5`, `timestamp_ms` 10735, 17 callbacks, 2176 bytes, PASS | FACT / LAB | ESP32.esp-capability `docs/evidence/2026-12-04-gate-rf-wifi-csi-88/csi5-a.json` |
| `EVID-144-CSI5B` | Second `RF.CSI.5`, same boot, `timestamp_ms` 38375, 8 callbacks | FACT / LAB | `csi5-b.json` |
| `EVID-144-CSI10` | First `RF.CSI.10`, `timestamp_ms` 43512, 28 callbacks, 3584 bytes | FACT / LAB | `csi10-a.json` |
| `EVID-144-CSI10B` | Second `RF.CSI.10`, `timestamp_ms` 53646, 32 callbacks, 4096 bytes | FACT / LAB | `csi10-b.json` |
| `EVID-144-AFTER` | `RF.CSI.5` after the matrix, `timestamp_ms` 271850, 19 callbacks, register image restored | FACT / LAB | `csi5-after.json` |
| `EVID-144-SNAP` | Home snapshot after the second 10 s hold | FACT / LAB | `rf-after-csi10.json` |
| `EVID-144-MATRIX` | Four RF states. The run's HTTP body did not arrive; this file is the later GET | FACT / LAB | `matrix-rf.json`, `rf-state-001.json` … `rf-state-004.json` |
| `EVID-144-ID` | `SYSTEM.INFO`, capability `0.9.0`, git `965595c5db48`, MAC `68:B6:B3:29:33:9C` | FACT / LAB | `system-info.json` |
| `EVID-144-RESTORE` | After the runs, HTTP status is esp-iq `0.3.4`, `sketchUsed` 1286064, `iqEnabled` true, `sysState` ready | FACT / LAB | `restored-status.json` |

The capability image SHA-256 is `f9408157d0cd28c4343fb7eabe81ba1c5b9e90f49e41c4f74b21b93bfbc70c09`, size 1335264. Firmware commit `965595c5db48`. `.89` was not opened.
