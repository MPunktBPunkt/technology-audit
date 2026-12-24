# A-2026-127 Evidence Index

```yaml
audit_id: A-2026-127
```

| Evidence-ID | Kind | Location / pointer | Notes |
|-------------|------|--------------------|-------|
| EVID-RX-CODE-RATES | desk code | `work/upstream/esp-sdr@3ab3b65` `main/targets/esp32s3/receiver.c` rate_bits; `main/common/burst_limits.h` rates | 80/40/16; B210 comment |
| EVID-RX-UPSTREAM-LPF | desk docs/code | `docs/rx-controls.md`; `main/common/rx_bandwidth.h` S3 13–69 | Upstream curve; not .88 MEASURED |
| EVID-RX-P4-AXIS | prior lab | esp-iq `docs/PHASE4-IQ-QUALITY.md` | Relative ±Fs/2 FFT axis |
| EVID-RX-P4-DC | prior lab | Phase 4 real A/B/C + DC section | DC / imbalance |
| EVID-RX-P7-CWMAP | prior lab | esp-iq `docs/PHASE7-CW-LOOPBACK.md`; `docs/evidence/phase7/cw-loopback/cw_loopback_summary.json` | CW relative map −30…+20 |
| EVID-RX-P7-LENGTH | prior lab | Phase 7 CW-04 length note | Length ≠ span |
| EVID-RX-P10-NCO | prior lab | esp-iq `docs/PHASE10-TX-CHARACTERIZATION.md`; `docs/evidence/phase10/frequency/frequency_summary.json` | 0.5–5 MHz mapping |
| EVID-IQ-LAB-S3-CAP | prior lab | A-2026-121 lab CAP16 | Reproducible CAP on `.88` |
| EVID-IQ-2026-11-29-REJ-80HOST | prior | A-2026-121 continuous reject | No full-rate host stream |
| EVID-AN-P14-ARCH | prior | A-2026-126 claims / PHASE14 docs | Analyzer constraints |
| EVID-RX-A127-CLEAN | new lab | `lab/2026-11-30-span/span40_clean_summary.json`, `amp_probe_10mhz.json` | Clean-amp NCO sweep |
| EVID-RX-A127-RAW40 | new lab | `lab/2026-11-30-span/span40_summary.json` | First sweep (sat-heavy) |
| EVID-RX-A127-RAW80 | new lab | `lab/2026-11-30-span/span80_summary.json` | RATE80 TX attempt |
| EVID-RX-A127-SOFTAP | new lab | `lab/2026-11-30-span/softap_edge.json` | SoftAP edge inconclusive |
| EVID-RX-A127-VERDICT | synthesis | `lab/2026-11-30-span/A127_VERDICT.json` | Layer stack + trusted ±5 MHz |

## Lab run card (EVID-RX-A127-CLEAN)

| Field | Value |
|-------|-------|
| Hardware RX | ESP32-S3 `.88` MAC `68:b6:b3:29:33:9c` |
| Firmware RX | esp-iq **0.3.0** (hub), CAP16 SerialLab |
| Hardware TX | ESP32-S3 `.89` `nco_iq_tx` 0.1.0-phase9 |
| Commit product | esp-iq `ac53c91` |
| esp-sdr pin | `3ab3b65bb62f2d9427ee33c2c3b627427e729294` |
| Config | CAP16 n=8192 rate=0 Fs=80e6 FREQ=2412; TX RATE40 NCO1 amp=120 HOLD=400ms |
| RF source | NCO IQ10 tone burst (relative BB) |
| Repetitions | 5 per frequency (plus amp probe 4×) |
| Analysis | `iq_quality.characterize` / FFT Hann; sat gate RMS≥170 |
| Result | Trusted core ±5 MHz; see REPORT |
| Evidence path | `audits/esp32-rx-capability-2026-11/lab/2026-11-30-span/` |
