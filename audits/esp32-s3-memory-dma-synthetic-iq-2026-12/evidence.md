# Evidence — A-2026-142

| ID | What | Status | Where |
|----|------|--------|-------|
| `EVID-142-HOLD` | First `PERIPHERAL.MEM.HOLD`, `timestamp_ms` 12134, PASS / MEASURED | FACT / LAB | ESP32.esp-capability `docs/evidence/2026-12-04-gate5-memory-dma-88/HOLD.json` |
| `EVID-142-HOLD2` | Second hold, same boot, `timestamp_ms` 47086 | FACT / LAB | `HOLD.repeat.json` in the same directory |
| `EVID-142-DMA` | First `PERIPHERAL.MEM.DMA`, `timestamp_ms` 39410, PASS / MEASURED | FACT / LAB | `DMA.json` |
| `EVID-142-DMA2` | Second DMA call, same boot, `timestamp_ms` 74337 | FACT / LAB | `DMA.repeat.json` |
| `EVID-142-BURST` | First `PERIPHERAL.MEM.BURST`, `timestamp_ms` 11048, PASS / MEASURED | FACT / LAB | `BURST.json` |
| `EVID-142-BURST2` | Second burst, same boot, `timestamp_ms` 46002 | FACT / LAB | `BURST.repeat.json` |
| `EVID-142-ID` | `SYSTEM.INFO`: capability `0.7.0`, git `78555a291280`, IDF v5.5.5, MAC `68:B6:B3:29:33:9C` | FACT / LAB | `SYSTEM.INFO.json` |
| `EVID-142-RESTORE` | After the runs, HTTP status is esp-iq `0.3.4`, `sketchUsed` 1286064, `iqEnabled` true, `sysState` ready | FACT / LAB | `restored-status.json` |

The capability image SHA-256 is `c56a8b3747e67c1cf59c58dbd768a755fc72e2b03e33c8231fc2316c200e3ab1`, size 1313120. Firmware commit `78555a291280`.
