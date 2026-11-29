# Lab: 2026-11-29 synthetic BLE 1M (A-2026-122 Phase 5)

No ESP32 RF. Deterministic pipeline only.

```bash
# from repo root
work/venv-phy122/bin/python \
  audits/esp32-raw-iq-ble-phy-2026-11/lab/2026-11-29-synthetic/tools/run_phase5.py
```

| Path | Role |
|------|------|
| `params.json` | Cited GFSK / rate / seed |
| `tools/` | packet, GFSK mod/demod, normalizer, runner |
| `vectors/` | ground-truth bits per case |
| `results/PHASE5-SUMMARY.json` | pass/fail matrix |

See [`../../SYNTHETIC-BLE-RESULT.md`](../../SYNTHETIC-BLE-RESULT.md).
