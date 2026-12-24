# Evidence — A-2026-125 (ESP32.esp-iq)

```yaml
audit_id: A-2026-125
updated: 2026-11-29
```

## Cross-referenced priors (not re-measured here)

| ID | Statement | Tag | Source |
|----|-----------|-----|--------|
| EVID-IQ-LAB-S3-CAP | CAP16 RX PASS on `.88` | FACT | A-2026-121 / C-IQ-008 |
| EVID-IQ-LAB-S3-SPEC-USB | On-chip SPEC PASS | FACT | A-2026-121 / C-IQ-011 |
| EVID-A124-RFM-SEPARATE | RFMonitor ≠ IQ backend | FACT/INFERENCE | A-2026-124 DECISION |
| EVID-WG-MODULE-PATTERN | WireGuard consumer = BaseModule + vendored core | FACT | esp32.wireguard tree |

## Phase 1 MEASURED (ESP32.esp-iq 0.1.0)

| ID | Statement | Tag | Notes |
|----|-----------|-----|-------|
| EVID-IQMOD-REPO | GitHub `MPunktBPunkt/ESP32.esp-iq` exists | FACT | Phase 0+ |
| EVID-IQMOD-DEFINE | `ESPHUB_ENABLE_IQ_MODULE` in ProjectConfig + `IQ=` build override | FACT | source |
| EVID-IQMOD-VENDOR | Vendor pin 1.12.0 @ `8201975…`; `hub_base_sync check` CLEAN; 0 forks | FACT | consumer SYNC.md |
| EVID-IQMOD-BUILD-ON | S3 compile ON → `iq.0.1.0.iq1.esp32s3.bin` (1251504 B, sha256 `d6014691…`) | FACT | Phase1 validation |
| EVID-IQMOD-BUILD-OFF | S3 compile OFF → `iq.0.1.0.iq0.esp32s3.bin` (1247520 B, sha256 `d8a59c4a…`) | FACT | Phase1 validation |
| EVID-IQMOD-BIN-STRINGS | OFF bin lacks `[IQ]` / `iqEnabled` / `/api/iq`; ON bin contains them | FACT | `strings` compare |
| EVID-IQMOD-BOOT-ON | `.88` UART boot shows `[MOD] begin iq` + `[IQ] module enabled` + `targetSupported=1` | FACT | ACM0 log |
| EVID-IQMOD-BOOT-OFF | `.88` UART boot reaches `ready` without `[IQ]` / `[MOD] begin iq` | FACT | ACM0 log |
| EVID-IQMOD-HTTP-ON | `/api/iq/status` 200 `begun=true`; `/api/ui/tabs` includes `iq`; `/` gzip 200; hub_ok | FACT | curl on .88 |
| EVID-IQMOD-HTTP-OFF | `/api/ui/tabs` → `[]`; no IQ status JSON 200 | FACT | curl on .88 |
| EVID-IQMOD-HUB-HEAD | During Phase1 hub working HEAD `f8c9f93…` ≠ pin; sync still uses pin | FACT | documented |

Primary artefacts live in product repo:  
`https://github.com/MPunktBPunkt/ESP32.esp-iq` → `docs/PHASE1-BUILD-VALIDATION.md`, `docs/evidence/phase1/`.

## Phase 2 MEASURED (ESP32.esp-iq 0.2.0)

| ID | Statement | Tag | Notes |
|----|-----------|-----|-------|
| EVID-IQMOD-CAP16-4096 | CAP16 4096@80 MS/s CRC-valid via EspSdrCaptureAdapter on `.88` | FACT | us≈56; multiple SHA-256 |
| EVID-IQMOD-CAP16-16380 | CAP16 16380@80 MS/s CRC-valid | FACT | us≈209; 32760 B |
| EVID-IQMOD-HOST-RT | UART host roundtrip preserves CRC (`tools/cap16_host.py`) | FACT | ACM0 115200 |
| EVID-IQMOD-ERR-RATE | Invalid rate/samples rejected (`ERR bad_rate` / `bad_samples`) | FACT | SerialLab |
| EVID-IQMOD-WIFI-RECOVER | After dump, WiFi stop/start restores Hub HTTP | FACT | soft connect alone failed |
| EVID-IQMOD-PIN | Adapter pin string `ESPARGOS/esp-sdr@3ab3b65…` | FACT | status/VERSION |

Product artefacts: `docs/PHASE2-CAP16-CAPTURE.md`, `docs/evidence/phase2/`.

## Phase 3 MEASURED (IQCAP / host visualization)

| ID | Statement | Tag | Notes |
|----|-----------|-----|-------|
| EVID-IQMOD-IQCAP-RT | CAP16 payload SHA-256 preserved inside IQCAP | FACT | `reference_captures.json` / IQCAP inspect |
| EVID-IQMOD-IQCAP-REF | Three reference IQCAP files created (A/B/C) | FACT | 4096/4096/16380 |
| EVID-IQMOD-IQ-STATS | Deterministic I/Q statistics emitted for references | FACT | `analysis_summary.json` |
| EVID-IQMOD-IQ-PLOTS | Time/scatter/spectrum PNGs generated from IQCAP | FACT | host prototype |
| EVID-IQMOD-WATERFALL | Burst waterfall PNG generated from reference burst set | FACT | not continuous-stream claim |
| EVID-IQMOD-FFT-AXIS | Baseband frequency axis derived from `sample_rate_hz` | FACT | ±40 MHz at 80 MS/s |
| EVID-IQMOD-SYNTH-10M | Synthetic +10 MHz tone recovered at expected FFT peak | FACT | `tone_10MHz_80Msps_4096.synthetic.json` |

Product artefacts: `docs/PHASE3-IQ-VISUALIZATION.md`, `docs/evidence/phase3/`.

## Phase 4 MEASURED / documented (IQ quality characterization)

| ID | Statement | Tag | Notes |
|----|-----------|-----|-------|
| EVID-IQMOD-P4-SYNTH | Synthetic DC/±1/±10 MHz/dual/amp/phase/noise matrix PASS | FACT | `iq_quality.py`; bin≈19.5 kHz |
| EVID-IQMOD-P4-REAL | A/B/C quality stats (DC, RMS, peaks, ±f energy) | FACT | A pure-DC; B/C ~+6 MHz class |
| EVID-IQMOD-P4-IMB | I/Q AC-RMS ratio ≈1.00–1.09 when AC present | FACT | cause UNKNOWN |
| EVID-IQMOD-P4-STAB | Capture-to-capture content not stationary | FACT | Phase-2 raw set re-analyzed |
| EVID-IQMOD-P4-WF | Burst waterfalls for synthetic + real multi-capture | FACT | still discrete bursts |
| EVID-IQMOD-P4-RFREF | Controlled RF generator / SA comparison | UNKNOWN | not run this session |
| EVID-IQMOD-P4-REMOTE | TCP sequenced remote-capture design assessed | INFERENCE | no firmware change |
| EVID-IQMOD-P4-DISP | ESP analysis-image feedback design assessed | HYPOTHESIS | not implemented |

Product artefacts: `docs/PHASE4-IQ-QUALITY.md`, `docs/evidence/phase4/`.

## Phase 5 MEASURED / documented (RF reference + remote IQTX)

| ID | Statement | Tag | Notes |
|----|-----------|-----|-------|
| EVID-IQMOD-P5-RFREF | Controlled RF generator / SA comparison | UNKNOWN | `rf_reference_unknown.json` |
| EVID-IQMOD-P5-IQTX | IQTX v1 TCP delivers CRC-valid CAP16 on :8745 | FACT | FW 0.3.0; `IQTX-TRANSPORT.md` |
| EVID-IQMOD-P5-SEQ | 10 consecutive remote captures, unique IDs | FACT | `remote_gate_summary.json` |
| EVID-IQMOD-P5-BIT | Dual LAST bit-identity (SHA/CRC/FFT/RMS) | FACT | WLAN ≠ sample mutation |
| EVID-IQMOD-P5-WF | Remote burst waterfall via existing analyzer | FACT | same iqviz path |
| EVID-IQMOD-P5-HTTP | HTTP capture response may drop; LAST recovers | FACT | WiFi recovery side effect |
| EVID-IQMOD-P5-BIN | `iq.0.3.0.esp32s3.bin` sha256 recorded | FACT | `docs/evidence/phase5/bin-sha256.txt` |

Product artefacts: `docs/PHASE5-RF-REMOTE.md`, `docs/evidence/phase5/`.

## Phase 6 MEASURED / documented (RF loopback SoftAP → CAP16)

| ID | Statement | Tag | Notes |
|----|-----------|-----|-------|
| EVID-IQMOD-P6-INV | Lab: one S3 RX (.88); classic ESP32 SoftAP TX on USB0; no 2nd S3 | FACT | inventory |
| EVID-IQMOD-P6-ONOFF | SoftAP ON↑ CAP16 RMS for ch1 (+48) and ch6 (+13) | FACT | `loopback_summary.json` |
| EVID-IQMOD-P6-SWEEP | RX tune sweep with SoftAP fixed; matched tune strong | FACT/INFERENCE | OFDM energy |
| EVID-IQMOD-P6-REP | N=10 remote captures; RMS variable; peak Hz unstable | FACT | OFDM+ambient |
| EVID-IQMOD-P6-REMOTE | All via IQTX :8745 → IQCAP analyzer | FACT | CAP16 unchanged |
| EVID-IQMOD-P6-S3TX | S3 tone/polar/raw-IQ TX not run | UNKNOWN | no 2nd S3 |

Product artefacts: `docs/PHASE6-RF-LOOPBACK.md`, `docs/evidence/phase6/`, `lab/softap-rf-source/`.

## Post-Phase 6 lab pin (FW 0.3.1)

| ID | Statement | Tag | Notes |
|----|-----------|-----|-------|
| EVID-IQMOD-P6P-FW031 | Product FW **0.3.1** ships `IQ WIFICH` STA channel readout | FACT | lab instrument for EXTERNAL_RF anchors; Phase 5 bin evidence remains 0.3.0 |
| EVID-IQMOD-P6P-A134 | Deep RX / SLZB attribution SoT continues in **A-2026-134** through Phase 2F | FACT | `SLZB_CH11_RF` NOT_PROVEN; EXTERNAL_RF@2437/@2462 PROVEN there |

## Rejected reopen attempts

Do not reopen without new lab evidence: continuous 80 MS/s host IQ; HTTP/SSE CAP16 bulk; RFMonitor hard hybrid; fake capture data as PASS; absolute dBm from int8; BLE demod claimed from ambient CAP16 alone; absolute RF Hz from ambient peaks alone; S3 TX FACT from SoftAP-only evidence.
