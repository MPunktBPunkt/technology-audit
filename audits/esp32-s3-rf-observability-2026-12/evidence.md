# Evidence — A-2026-145

| ID | What | Status | Where |
|----|------|--------|-------|
| `EVID-145-CSI-A` | First boot, first `RF.CSI.5`, `timestamp_ms` 20370, 21 callbacks, 2688 bytes | FACT / LAB | ESP32.esp-capability `docs/evidence/2026-12-04-gate-rf-observability-88/csi5-a.json` |
| `EVID-145-CSI-B` | First boot, second `RF.CSI.5`, `timestamp_ms` 25526, 19 callbacks, 2432 bytes | FACT / LAB | `csi5-b.json` |
| `EVID-145-CSI-C` | Second boot, `timestamp_ms` 5876, 17 callbacks, 2432 bytes, `len_max` 384 | FACT / LAB | `csi5-c.json` |
| `EVID-145-CSI-D` | Second boot, `timestamp_ms` 11033, 19 callbacks, 2432 bytes, length 128 | FACT / LAB | `csi5-d.json`, `rf-state-002.json` |
| `EVID-145-ROUTE-C` | GPIO4 sample, input buffer on, first window | FACT / LAB | `route-c.json` |
| `EVID-145-ROUTE-D` | GPIO4 sample, second window, same boot | FACT / LAB | `route-d.json` |
| `EVID-145-HEADERS` | Header survey recorded with the measurements | FACT / DESK | `README.md` in that evidence directory |
| `EVID-145-RESTORE` | After the runs, HTTP status is esp-iq `0.3.4`, `sketchUsed` 1286064, `iqEnabled` true, `sysState` ready, phase `5-remote-iqtx` | FACT / LAB | `restored-status.json`, `restored-iq.json` |

The measured image SHA-256 is `999a2efda1015dd555c532d9f018564c75c47348a3bdd5a16f7cf52194f43c7b`, size 1337616, git `8314f937b880`. The earlier image on the same day, git `fa153763e369`, is the first boot's CSI holds. `.89` was not opened.
