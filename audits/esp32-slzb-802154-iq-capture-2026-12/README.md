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

## Phase 2c

PARTIAL — coordinator WXKG edges proven under zigbee.0 ZNP ownership; CAP16 RF attribution NOT PROVEN.  
SoT: `docs/evidence/phase18-a134-slzb-iq/phase2c/` · `PHASE2C-REPORT.md`.

## Phase 2d

FAIL — CH25 idle CAP16 sat_frac identical to CH11 (0.75); environment NOT IMPROVED; armed press on CH25 produced no coordinator edge (WXKG not live after channel move). Flat-DC CAP16 saturation remains primary blocker.  
SoT: `docs/evidence/phase18-a134-slzb-iq/phase2d/` · `PHASE2D-REPORT.md`.

Classification boundary (Phase 2d):

| Class | Content |
|-------|---------|
| FACT | channel 11↔25 via adapter native; dual baselines; armed CAP16 trial; restore to CH11 |
| INFERENCE | CH25 does not clear sat duty; sat often flat-DC artifact |
| HYPOTHESIS | RX/CAP16 path state vs ambient-only |
| UNKNOWN | abs Hz/dBm; rejoined-CH25 attribution |
| REJECTED | LO=RF; channel-change ⇒ quieter Zigbee; PASS without IQ correlation |

## Phase 2e

PASS — CAP16 acquisition trust restored. Pre-fix matrix proved exact sticky constant-rail replay (`sha256=19d396bc…`, RMS≈179.6 flat-DC). Root class: acquisition artifact after WiFi/PHY cycle (not host USB replay). Fix: `wait_sta_assoc` + reject/retry constant packed IQ. Post-fix regression: Matrix A 5/5 trusted unique SHA, 0 exact-replay pairs. **No** 802.15.4 / Aqara RF attribution claimed.  
SoT: `ESP32.esp-iq` `docs/evidence/phase18-a134-slzb-iq/phase2e/` · `PHASE2E-REPORT.md`.

| Class | Content |
|-------|---------|
| FACT | byte-identical sticky rail pre-fix; CRC host=device; post-fix trusted diversity |
| INFERENCE | Phase2d sat pattern dominated by CAP16 path artifact |
| REJECTED | host/USB replay; Zigbee detection from Phase2e |

## Phase 2f

PASS — measurement chain / Aqara NOT_REACHED. CAP16 burst-loop Sentinel (Phase15/16 reuse; no true continuous dump) + relative band-energy trigger + Phase2e INVALID_CAPTURE rail reject. Controlled `.89` CW: detection_rate=1.0, capture_success_rate=1.0, false_trigger_rate=0.0 (8/8). WXKG LQI=10 → press campaign not started. No decoder.  
SoT: `ESP32.esp-iq` `docs/evidence/phase18-a134-slzb-iq/phase2f/` · `PHASE2F-REPORT.md`.

| Class | Content |
|-------|---------|
| FACT | baseline trust; .89 8/8 RF ENERGY EVENT + trusted CAP16; LQI=10 skip |
| INFERENCE | chain ready for live-ED attribution trials |
| REJECTED | continuous DMA stream invention; dBm claims; merged Aqara PASS |

## Phase 2g

PASS — measurement chain (cadence PARTIAL). On-device CAP16 cadence/sentinel without per-dump WiFi cycle; Phase2e rail-retry retained. Controlled `.89` **2 ms** HOLD detection_rate=1.0 with latched CAP16. WSDCGQ LQI≈200 preferred over WXKG LQI=10; overnight sensor arm. No decoder.  
SoT: `ESP32.esp-iq` `docs/evidence/phase18-a134-slzb-iq/phase2g/` · `PHASE2G-REPORT.md`.

| Class | Content |
|-------|---------|
| FACT | dense dumps w/o WiFi teardown; 2 ms pulse detect; WSDCGQ live |
| INFERENCE | on-device required for Zigbee-length pulses |
| UNKNOWN | soak-rail mechanism; overnight Δt pending |