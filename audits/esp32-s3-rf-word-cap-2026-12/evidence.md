# Evidence — A-2026-149

| ID | What | Status | Where |
|----|------|--------|-------|
| `EVID-149-WORD` | Eleven rows, `W_observed`, `W_expected`, difference 0, 24-bit binary | FACT / DESK | ESP32.esp-capability `docs/evidence/2026-12-04-gate-rf-register-decode-88/channel-frequency-word.csv` and `.json`, from A-2026-147 `softap/` |
| `EVID-149-FORMULA` | `rfpll_set_freq` operations and the literal `0xbb8` | FACT for the recorded operations and the literal. The closed form is the reduction | `source-correlation.md`, esp-iq `docs/evidence/phase18-a134-slzb-iq/pll-probe/REPORT.md` |
| `EVID-149-RAMP` | `0x62:01` equals `0x62:05`, strictly decreasing, repeats match | FACT / DESK | same CSV, A-2026-147 JSON |
| `EVID-149-CROSS` | `.89` cap 220 at the 2412 call and 224 at the 2405 request | FACT / LAB for those snapshots. Slope not transferred | A-2026-139, `cross-board-cap-analysis.md` |

No new capture. `.88` was already esp-iq `0.3.4`. `.89` was not opened.
