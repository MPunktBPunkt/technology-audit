# Evidence — A-2026-147

| ID | What | Status | Where |
|----|------|--------|-------|
| `EVID-147-SWEEP` | Fourteen associated HT20 snapshots, channels 1–11, same BSSID, traffic both ways, re-read diff 0 | FACT / LAB | ESP32.esp-capability `docs/evidence/2026-12-04-gate-rf-channel-sweep-88/softap/channel-sweep.json` and `ch01-a.json` through `ch11-b.json`, `ch02.json`–`ch05.json`, `ch07.json`–`ch10.json` |
| `EVID-147-MATRIX` | Five bytes `CHANNEL_CORRELATED`, twenty-three `UNCHANGED`, repeats identical | FACT / LAB | `softap/register-delta-matrix.csv`, `softap/register-delta-report.md` |
| `EVID-147-CH11` | Channel 11 on this SoftAP matches the 28-byte associated image in A-2026-146 | FACT / LAB | `softap/ch11-a.json` and `ch11-a.json` in the parent evidence directory |
| `EVID-147-CH12` | Channel 12 rejected with `err` 258, operating channel stayed 10. Channel 13 was not sent | FACT / LAB | `softap/ch12-rejected.json` |
| `EVID-147-RESTORE` | `.88` back to esp-iq `0.3.4`, `.89` back to esp-iq `0.3.8`, both Wi-Fi connected, iq phase `5-remote-iqtx` | FACT / LAB | `softap/restored-88-status.json`, `softap/restored-88-iq.json`, `softap/restored-89-status.json`, `softap/restored-89-iq.json` |

The measured image SHA-256 is `cb61b2b776273988a302f37f4957ee2482a15ca41be34615ed7193cf86839530`, size 1340672, git `8865666ebba0`, build `2026-12-04T19:45:39Z`, IDF v5.5.5. Register reads used `rom_chip_i2c_readReg` except block `0x66`, which used `regi2c_ctrl_read_reg`. No write symbol was called.
