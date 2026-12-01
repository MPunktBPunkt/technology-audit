# A-2026-134 — SLZB-06 802.15.4 IQ Capture

```yaml
audit_id: A-2026-134
title: SLZB-06 Coordinator Source Characterization & 802.15.4 IQ Capture
status: evidence
date: 2026-12-01
product_repo: ESP32.esp-iq
```

## Phase 1

FAIL — SLZB-attributed burst not proven (ambient + TX flood method).  
SoT: `docs/evidence/phase18-a134-slzb-iq/` in ESP32.esp-iq.

## Phase 2

FAIL — minimal A/B/A (`≤3 AF.DataRequest` / CAP16) still **NOT PROVEN**.  
SoT: `docs/evidence/phase18-a134-slzb-iq/phase2/` · script `host/analyzer/tests/live_a134_phase2_aba.py`.

Classification boundary:

| Class | Content |
|-------|---------|
| FACT | SLZB config; ZNP TX commands; CAP16 config; IQ/spectra/time series |
| INFERENCE | A/B/A energy ratios (here: no TX elevation) |
| HYPOTHESIS | 802.15.4-like structure if attributed |
| UNKNOWN | PHY decode, absolute Hz/dBm, exact geometry distance |
| REJECTED | Decode claims; PASS from single FFT; 28k-frame floods |

## Related

A-2026-132 (C6/H2 sniffer architecture), A-2026-133 / Phase 17B, A-2026-127 trust/saturation.
