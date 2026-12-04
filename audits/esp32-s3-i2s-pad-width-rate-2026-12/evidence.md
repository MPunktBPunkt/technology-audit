# Evidence — A-2026-141

| ID | What | Status | Where |
|----|------|--------|-------|
| `EVID-141-WIDTH` | First `PERIPHERAL.I2S.WIDTH`, `timestamp_ms` 7488, PASS / MEASURED | FACT / LAB | ESP32.esp-capability `e9baee33a42e`, `docs/evidence/2026-12-04-gate4-i2s-characterization-88/PERIPHERAL.I2S.WIDTH.json` |
| `EVID-141-WIDTH2` | Second width call, same boot, `timestamp_ms` 56997 | FACT / LAB | `PERIPHERAL.I2S.WIDTH.repeat.json` in the same directory |
| `EVID-141-RATE` | First `PERIPHERAL.I2S.RATE`, `timestamp_ms` 15926, PASS / MEASURED | FACT / LAB | `PERIPHERAL.I2S.RATE.json` |
| `EVID-141-RATE2` | Second rate call, same boot, `timestamp_ms` 57262 | FACT / LAB | `PERIPHERAL.I2S.RATE.repeat.json` |
| `EVID-141-ID` | `SYSTEM.INFO`: capability `0.6.0`, git `b81156ea1fa8`, IDF v5.5.5, MAC `68:B6:B3:29:33:9C` | FACT / LAB | `SYSTEM.INFO.json` |
| `EVID-141-RESTORE` | After the runs, HTTP status is esp-iq `0.3.4`, `sketchUsed` 1286064, `iqEnabled` true, `sysState` ready | FACT / LAB | `restored-status.json` |

The capability image SHA-256 is `104a63596ee74ae74e3f9dd1b62aa2b58dbd3bff32aadb420012f6ab7f607087`, size 1300048. Firmware commit `b81156ea1fa8`. Evidence commit `e9baee33a42e969171fece775ba1daecc27a1277`.
