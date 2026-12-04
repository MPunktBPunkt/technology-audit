# Evidence — A-2026-140

| ID | What | Status | Where |
|----|------|--------|-------|
| `EVID-140-LOOP` | First `PERIPHERAL.I2S.LOOPBACK` on `.88`, `timestamp_ms` 18941, PASS / MEASURED | FACT / LAB | ESP32.esp-capability `b01f1ac976ae`, `docs/evidence/2026-12-04-gate3-i2s-loopback-88/PERIPHERAL.I2S.LOOPBACK.json` |
| `EVID-140-REPEAT` | Second call, same boot, `timestamp_ms` 28363, PASS / MEASURED | FACT / LAB | same directory, `PERIPHERAL.I2S.LOOPBACK.repeat.json` |
| `EVID-140-ID` | `SYSTEM.INFO` on that boot: capability `0.5.0`, git `bbc4849a7233`, IDF v5.5.5, MAC `68:B6:B3:29:33:9C` | FACT / LAB | `SYSTEM.INFO.json` in the same directory |
| `EVID-140-RESTORE` | After the runs, HTTP status is esp-iq `0.3.4`, `sketchUsed` 1286064, `iqEnabled` true | FACT / LAB | `restored-status.json` in the same directory |

The capability image SHA-256 is `f2eceaf560f6120a09ad3ebb7d841cb3595867d4ce1ea673364ea92b0932cdd5`, size 1293600. The restored iq `0.3.4` image SHA-256 is `d263855a2a7bd4057eb3d6650740dc8eeeff99623f818be3f65331d772221a5a`, size 1286064.
