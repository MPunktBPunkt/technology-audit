# Evidence — A-2026-146

| ID | What | Status | Where |
|----|------|--------|-------|
| `EVID-146-CH11A` | First associated hold, channel 11, 74 callbacks, 26624 bytes, 28 register bytes | FACT / LAB | ESP32.esp-capability `docs/evidence/2026-12-04-gate-rf-channel-sweep-88/ch11-a.json` |
| `EVID-146-CH11B` | Second hold, same boot, 90 callbacks, 31744 bytes, the same 28 bytes | FACT / LAB | `ch11-b.json` |
| `EVID-146-DELTA` | All 28 bytes UNCHANGED between the two holds. No other channel was measured | FACT / LAB | `register-delta-matrix.csv` |
| `EVID-146-RESTORE` | After the holds, HTTP status is esp-iq `0.3.4`, `sketchUsed` 1286064, `iqEnabled` true, `sysState` ready, phase `5-remote-iqtx` | FACT / LAB | `restored-status.json`, `restored-iq.json` |

The image SHA-256 is `a801709f7b0c0d0012803804d9b7a60dd4dd0e69f8ecda280c8855ad22dc55d0`, size 1339216, git `59bf7b7e9bfa`. The access point was still channel 11 with automatic selection enabled after the holds. `.89` was not opened.
