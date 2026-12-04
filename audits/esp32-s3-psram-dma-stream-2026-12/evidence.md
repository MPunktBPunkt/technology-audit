# Evidence — A-2026-143

| ID | What | Status | Where |
|----|------|--------|-------|
| `EVID-143-STREAM` | First `PERIPHERAL.MEM.STREAM`, `timestamp_ms` 9009, FAIL / MEASURED, reason `below_32` | FACT / LAB | ESP32.esp-capability `docs/evidence/2026-12-04-gate6-psram-stream-88/STREAM.json` |
| `EVID-143-STREAM2` | Second stream, same boot, `timestamp_ms` 49316 | FACT / LAB | `STREAM.repeat.json` in the same directory |
| `EVID-143-ID` | `SYSTEM.INFO`: capability `0.8.0`, git `30cdfa6e08fc`, IDF v5.5.5, MAC `68:B6:B3:29:33:9C` | FACT / LAB | `SYSTEM.INFO.json` |
| `EVID-143-RESTORE` | After the runs, HTTP status is esp-iq `0.3.4`, `sketchUsed` 1286064, `iqEnabled` true, `sysState` ready | FACT / LAB | `restored-status.json` |

The capability image SHA-256 is `d23032cdba7ff7d4ed11976e0e74609d28baa6ad0e2efd8165395057f98d99f0`, size 1318496. Firmware commit `30cdfa6e08fc`.
