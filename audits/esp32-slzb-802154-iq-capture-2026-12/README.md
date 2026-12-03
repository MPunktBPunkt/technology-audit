# A-2026-134 — SLZB-06 802.15.4 IQ Capture

```yaml
id: esp32-slzb-802154-iq-capture-2026-12
audit_id: A-2026-134
title: SLZB-06 Coordinator Source Characterization & 802.15.4 IQ Capture
project_id: esp32-esp-iq
started: 2026-12-01
updated: 2026-12-02
status: evidence
profile: lab-tool
environment: lab
standard_version: "0.7.2"
product_repo: ESP32.esp-iq
fw_pin: "0.3.1"
technologies:
  - esp32-undoc-iq-rx
  - zigbee
  - ieee802154
related_audits:
  - esp32-esp-iq-2026-11
  - esp32-zigbee-sensor-forensics-2026-11
  - esp32-rf-iq-characterization-2026-11
  - esp32-rx-capability-2026-11
note: >
  Early Phase 2e/2f (lowercase) = CAP16 trust / Sentinel chain.
  Later Phase 2E/2F (uppercase) = RX characterization / EXTERNAL_RF@2462.
  Product SoT under docs/evidence/phase18-a134-slzb-iq/.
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

## Phase 2h

PARTIAL — WLAN frequency anchor PASS (1 EXTERNAL_RF point via Fritz STA + FW **0.3.1** `IQ WIFICH`); multi-point mapping INFERENCE; WSDCGQ RF attribution **NOT PROVEN**. Single-point ratio metric suggested ~+25 MHz label offset — **not** closed as FACT (energy metric disagrees).  
SoT: `ESP32.esp-iq` `docs/evidence/phase18-a134-slzb-iq/phase2h/` · `PHASE2H-REPORT.md`.

| Class | Content |
|-------|---------|
| FACT | FW 0.3.1 + `IQ WIFICH`; STA CH6@2437 known RF; trusted LO-dependent WLAN response |
| INFERENCE | possible ~+25 MHz LO-label vs RF (ratio-only, single channel) |
| REJECTED | `.89` loopback as absolute RF calibration; WSDCGQ PASS |

## Phase 2i

PARTIAL — digital rate/BW selectable FACT (codes 0/1/6 → 80/40/16 MS/s; no separate analog-BW register); SLZB stack TX confirmed (`tx_ok` floods); ESP TX−idle RF contrast **NOT PROVEN**. Sentinel latches without TX>idle → ambient false trips. Floor forensics: −540 kHz shared TX/idle; rail ≠ Phase2e sticky. RAW decode/FFT pipeline PASS (synthetic) + WLAN/BT raw persisted.  
SoT: `…/phase2i/` · `PHASE2I-REPORT.md`, `PHASE2I-FLOOR-FORENSICS-REPORT.md`, `RAW-PIPELINE-AUDIT-REPORT.md`.

| Class | Content |
|-------|---------|
| FACT | rate codes set digital Nyquist; SLZB CH11 stack TX; no meaningful TX>idle at LO2405; OBW90≈12 MHz not Zigbee-typical |
| INFERENCE | Fall C/D — stack TX ≠ ESP-visible 802.15.4 lobe |
| REJECTED | Sentinel latch alone as SLZB RF PASS; prove 25/30 MHz offset from this run |

## Phase 2j

PARTIAL — EXTERNAL_RF Fritz CH6@2437 with LO∈{2437,2412,2405,2462}×rate 0/1/6. LO=RF=2437 → WLAN lobe near BB≈0 (**FACT**). Offset LOs: no WLAN-scale lobe at ±25/±32 MHz → analog RX acceptance **near-LO only** (≪ digital Nyquist). Occupied width ≈9 MHz across rates. −540 kHz = FIXED-BB ARTIFACT CANDIDATE (dominant @ LO2405).  
SoT: `…/phase2j/` · `PHASE2J-REPORT.md`.

| Class | Content |
|-------|---------|
| FACT | EXTERNAL_RF@2437 LO≈RF → BB≈0; no usable ±40 MHz RF window for this WLAN; −540 kHz ≠ WLAN lobe |
| INFERENCE | analog frontend filter dominates observed BW |
| REJECTED | plan Zigbee searches assuming rate0 ⇒ ±40 MHz RF coverage |
| UNKNOWN | exact analog −3 dB edge; wide-offset identity mapping |

## Phase 2k (+ 2k-D)

PARTIAL — 2k-A/B PASS (LO2405 floor ≫ LO2437; empirical WLAN passband −6 dB ≈ (−12,+10) MHz). 2k-C Case D: SLZB CH11 @ LO2403/05/07 → **`SLZB_CH11_RF = NOT_PROVEN`**. 2k-D PASS: controlled `.89` +3 MHz CW visible at both LO2437 and LO2405 → massive LO2405 off-DC deafness **REJECTED**; DESENSE **NOT_SUPPORTED**.  
SoT: `…/phase2k/` · `PHASE2K-REPORT.md`, `PHASE2K-D-REPORT.md`.

| Class | Content |
|-------|---------|
| FACT | passband curve; −540 kHz IDLE/TX stable; relative Off-DC CW @ both LOs |
| INFERENCE | TX−idle under −540 floor cannot reliably reveal weak Zigbee |
| REJECTED | RMS alone ⇒ AGC desense; SLZB RF proven |
| UNKNOWN | NEAR_DC_MASKING as sole Phase-2i-miss explanation |

## Phase 2E (RX characterization)

PARTIAL — systematic `.88` RX characterization strong; SLZB nearfield attempt still **`SLZB_CH11_RF = NOT_PROVEN`**. Relative CW ±8 MHz @ LO2437 tracks Δf; floor/waterfall evidence; dynamic amp response non-monotonic → dBm **NOT_AVAILABLE**.  
SoT: `…/phase2e-rx-characterization/` · `PHASE2E-RX-CHARACTERIZATION-REPORT.md`.

| Class | Content |
|-------|---------|
| FACT | relative frequency response; −540 kHz floor; no reproducible SLZB TX−idle lobe |
| INFERENCE | miss more likely coupling/timing than RX deafness |
| REJECTED | «SLZB sendet nicht»; `.89` as absolute RF anchor; amp→dBm |

## Phase 2F (RF anchor) + dump-distribution addendum

PARTIAL — second EXTERNAL_RF@**2462** (WIFICH CH11) LO=2462 → BB≈0 **PROVEN**; local two-point affine `a≈1,b≈0` **PARTIAL** (local only); `WIDE_OFFSET_MAPPING` **UNKNOWN**. r500@LO2405 CHARACTERIZED (window overlaps −540 kHz artifact — not a Zigbee detector). Operator-confirmed physical nearfield (addendum supersedes prior geometry caveat). 108 unique SLZB dumps: Off-DC TX−idle **NOT_OBSERVED** as reproducible separation; `SLZB_BURST_IN_APERTURE: WEAK_PARTIAL` ≠ PROVEN. Gate **B** → **no WSDCGQ**.  
SoT: `…/phase2f-rf-anchor/` · `PHASE2F-REPORT.md`, `PHASE2F-ADDENDUM-DUMP-DISTRIBUTION.md`.

| Class | Content |
|-------|---------|
| FACT | EXTERNAL_RF_2437 + EXTERNAL_RF_2462; nearfield geometry; r500 anomaly class; 108-dump forensics |
| INFERENCE | aperture/timing/duty still plausible miss modes; “too far” rejected as primary |
| REJECTED | global LO→RF law; r500 alone as Zigbee present/absent; WEAK_PARTIAL as detection success |
| UNKNOWN | absolute dBm / coupling; on-air duty vs CAP16 aperture |

## Current register (post-2F)

| Claim | Status |
|-------|--------|
| CAP16 acquisition trust (Phase 2e) | PASS / restored |
| EXTERNAL_RF@2437 / @2462 (LO≈RF → BB≈0) | PROVEN |
| Local identity affine | PARTIAL |
| Analog usable BW ≪ digital Nyquist | FACT / INFERENCE |
| −540 kHz fixed-BB artifact @ LO≈2405 | CHARACTERIZED |
| `SLZB_CH11_RF` / Zigbee attribution | **NOT_PROVEN** |
| WSDCGQ attribution | NOT_STARTED (Gate B) |
| Absolute Hz/dBm / wide-offset map | UNKNOWN |
| Decoder | not in scope |

## Format gate + Phase 3A (2026-12-03)

- Product SoT: `docs/CAP16-RAW-FORMAT.md` — new RAW sidecars require `format` + `format_check` (Q_wire=−Q, aperture_s, device/port, metric units). Legacy `windows.*.energy` UNSPECIFIED for slopes.
- Phase 3 plan: `docs/evidence/phase18-a134-slzb-iq/PHASE3-PLAN.md` — order 2G → 3A → 3B. **PHY FACT:** single CAP16 dump max **N=16380** (`DUMP_CTRL` packing); 4–50 ms aperture ⇒ Stage‑2 multi-dump/PSRAM ring, not larger N.
- Phase 3A offline COMPLETE: `phase3a-agc/PHASE3A-AGC-CHARACTERIZATION-REPORT.md` — E∝amp² **REJECTED**; clip onset amp500; high-floor @2405 ≠ amp steps @2437.

| Class | Content |
|-------|---------|
| FACT | format contract; PHY N≤16380; Char‑D non-monotonic amp table |
| REJECTED | clean linear `.89` amp scale; single-shot N=64k/256k on CAP16 dump path |
| NEXT | 3B Stage2 multi-dump/PSRAM ring (single-shot long N blocked by DUMP_CTRL) |

## Phase 2G (2026-12-03) — duty test COMPLETE

Live: SLZB CH11, N=**16380** (~1.02 ms), LO**2403**/**2407**, 200 TX + 100 IDLE each, format-gated (600/600). Flood ~27 accepts/s, payload 100 B, SetTxPower req value 5 (rsp=0 ambiguous; **absolute dBm UNKNOWN**).

**`SLZB_BURST_IN_APERTURE: NOT_OBSERVED`** — Off-DC TX does not exceed IDLE_max on either LO (Fall B). **`SLZB_CH11_RF: NOT_PROVEN`**. −540 kHz artifact TX≈IDLE. Does **not** prove “SLZB emits no RF”.

### Stimulus assurance correction (2026-12-03)

| Item | Result |
|------|--------|
| Destination | `DstAddr=0xFFFF` **broadcast** (FACT) |
| Broadcast MAC-ACK | **NOT_APPLICABLE** |
| Prior `tx_ok`⇒ACK/RF inference | **REJECTED** (`tx_ok` = AF.DataRequest SREQ accept only) |
| `TX_POWER_ABSOLUTE` | **UNKNOWN** |
| `STIMULUS_RF_ASSURANCE` | **INCOMPLETE** |
| Measurement | remains **COMPLETE** |

SoT: `ESP32.esp-iq` `docs/evidence/phase18-a134-slzb-iq/phase2g-duty/PHASE2G-REPORT.md` + `PHASE2G-STIMULUS-AUDIT-REPORT.md`.

### Stimulus CONFIRM (2026-12-03) — MAC TX attempt

| Item | Result |
|------|--------|
| Broadcast DataConfirm SUCCESS | **NOT_PROVEN** (0/40 @3 s, 0/20 @15 s) |
| Unicast DataConfirm | **40/40 `MAC_NO_ACK` (0xE9)** ≈12 s |
| `MAC_TX_ATTEMPT` | **PROVEN** (unicast path) |
| `STIMULUS_PHANTOM` | **REJECTED** |
| Off-DC metric | +540 kHz mirror excluded; old “8 outliers” mostly artifact bleed |
| 3B | still **not** auto-opened (broadcast SUCCESS gate unmet) |

SoT: `PHASE2G-CONFIRM-REPORT.md`.

### Phase 2H (2026-12-03) — Unicast TX window ↔ CAP16 RX

Controlled `0x6DE4` MAC_NO_ACK while dense CAP16 N=16380 @ LO2403 (15 MAC / 30 IDLE+30 TX) and LO2407 (8 / 15+15). Overlap **PROVEN**; Zigbee-band A-vs-IDLE **NOT_OBSERVED**.

| Item | Result |
|------|--------|
| `MAC_TX_ATTEMPT` | PROVEN |
| `EXACT_RF_TIMESTAMP` | UNKNOWN |
| `SLZB_RF_AT_CAP16` | **NOT_OBSERVED** |
| `SLZB_CH11_RF` | NOT_PROVEN |
| `RX_SIDE_HYPOTHESIS` | **STRONGLY_SUPPORTED** |
| 3B | still not implemented |

SoT: `ESP32.esp-iq` `docs/evidence/phase18-a134-slzb-iq/phase2h-rx-decision/PHASE2H-RX-DECISION-REPORT.md`.

### LO channel scan (2026-12-03) — measurement

Unique CAP16 LO=2402…2480 @ rate6 N=16380; format_ok 79/79. Heuristic EXTERNAL_RF YES only 2402–2411 (DC-bin; identity UNKNOWN). WIFICH=CH11/2462 energy NOT_OBSERVED in-aperture.

SoT: `ESP32.esp-iq` `docs/evidence/phase18-a134-slzb-iq/lo-channel-scan/LO-CHANNEL-SCAN-REPORT.md`.

### Source audit (2026-12-03) — RF/LO/CAP modes

Source forensics against esp-iq CAP path + desk `esp-sdr@3ab3b65` (no new RAW campaign).

| Item | Result |
|------|--------|
| CAP16 | wire **16-bit (8+8)**; rate independent (0/1/6 → 80/40/16 MS/s) |
| CAP20 | **FOUND upstream** (`pack_iq` IQ10); **NOT in esp-iq product source**; ≠ 20 MS/s; same Max N |
| Max N | **16380** = S3 dump SRAM aperture (`IQ_WORDS` / DUMP_CTRL) |
| FREQ/LO | receive LO label; esp-iq soft clamp 2400–2484 via `set_chanfreq`; upstream FREQ 100–6000 |
| NCO | **≠** RX LO (TX lab path) |
| Analog BW | upstream `BANDWIDTH`/BBTOP; **not ported** in esp-iq CAP |
| Corrected | CAP16≠16 MS/s; CAP20≠20 MS/s; CAP20 does not extend aperture |

SoT: `ESP32.esp-iq` `docs/evidence/phase18-a134-slzb-iq/source-audit/RF-LO-CAPTURE-SOURCE-AUDIT-REPORT.md`.


### RX bandwidth cause analysis (2026-12-03)

| Item | Result |
|------|--------|
| ANALOG_BW ≠ NYQUIST_BW | **FACT** |
| esp-iq CAP writes BANDWIDTH/BBTOP? | **No** (PHY auto / unread) |
| ~13–69 MHz upstream | approx. two-sided noise-width (−3 dB full-width style), not datasheet edge |
| Phase2H Zigbee miss explained by BANDWIDTH? | **NOT_SUPPORTED** (±2 MHz inside empirical passband) |
| LO-scan EXTERNAL_RF YES | **REJECTED as RF anchors** (DC-locked) |
| LO2469 anomaly | **NOT_REPRODUCIBLE** |
| CAP20 now? | **No** (no timing benefit) |
| Next | Stage-2 multi-dump primary; optional BANDWIDTH lab falsifier |

SoT: `ESP32.esp-iq` `docs/evidence/phase18-a134-slzb-iq/source-audit/RX-BANDWIDTH-CAUSE-ANALYSIS-REPORT.md`.

### RFPLL source forensics (2026-12-03) — A-2026-135

Desk read of eSpDR `f279bf8`, esp-sdr `3ab3b65`, esp-iq `prepare_rx`, and esp32-iq-tx `cf88cb6`. No new RAW.

| Item | Result |
|------|--------|
| Product `FREQ 2405` | `set_chanfreq(2405, 0)` only. No `W`, no `0x63`, no 5/6 bit |
| Upstream `FREQ 2405` | `set_chanfreq(2412, 0)` + `set_rf_freq_offset(0, 2405, 0)`. Different call |
| SDM formula | FACT of eSpDR `lo_plan.h`. Not the product writer. ROM body UNKNOWN |
| 5/6 | Adopted into esp-sdr by `9cfc5e0fbf` (credits eSpDR). Not ported to esp-iq. Off at 2405 |
| S3 VCO scan | Not in open product/esp-sdr S3 code. Present in eSpDR and on S2 |
| API OK | Does not read PLL lock |
| CAP16 / CAP20 / Nmax | Prior facts stand (16380 software cap, bank 16384, CAP20 is a packer) |

SoT: `audits/esp32-s3-rfpll-source-forensics-2026-12/`.
