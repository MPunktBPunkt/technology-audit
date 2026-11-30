# A-2026-127 Report — ESP32-S3 Effective RX Analysis Bandwidth

```yaml
audit_id: A-2026-127
status: PARTIAL
date: 2026-11-30
```

## Executive Summary

The ESP32-S3 CAP16 path (esp-iq 0.3.0 / esp-sdr@`3ab3b65`) captures complex baseband bursts at nominal **80 / 40 / 16 MS/s**. Digital Nyquist therefore spans **±40 / ±20 / ±8 MHz**, but that is **not** the trusted analysis span.

**Trusted analysis span = ±5 MHz** (relative baseband, clean frames, |mapping error| ≤ 50 kHz, image rejection typically ≥ 20 dB). Basis: Phase-10 NCO characterization (A-2026-123 / esp-iq Phase 10) plus A-127 clean-amp NCO corroboration on `.88`/`.89`.

**Observed CW frequency-location span = −30 … +20 MHz** (Phase-7 TXTONE relative mapping, zero bin error on offset points) — location FACT, **not** elevated to full trusted analysis (amplitude/IRR not uniform).

**REJECTED:** treating full ±40 MHz Nyquist as analyzer-trusted; absolute RF Hz/dBm from CAP16 alone; continuous 80 MS/s host streaming (prior).

## Audit Question

> Welchen simultanen, praktisch nutzbaren und reproduzierbar analysierbaren Frequenzausschnitt im 2,4‑GHz-Band kann der aktuelle ESP32-S3/CAP16-RX-Pfad tatsächlich erfassen?

Layer model used:

```text
Nominal Sample Rate
        ↓
Digital Capture Bandwidth   (±Fs/2)
        ↓
Observed Spectral Span      (relative BB peaks seen)
        ↓
Usable Measurement Span     (after excluding saturated / DC-broken frames)
        ↓
Trusted Analysis Span       (mapping + IRR + repeatability gates)
```

## Scope

- In: CAP16 RX on lab `.88`; relative BB frequency mapping; DC/image/amplitude; rate codes 0/1/6; capture length vs instantaneous span; architecture impact for esp-iq Analyzer.
- Out: Absolute RF calibration; dBm; Zigbee; ambient BLE CRC; TX capability audit (A-2026-128); Analyzer UI implementation.

## Non-Scope

- Replacing A-2026-126 architecture claims.
- Declaring foreign-repo bandwidth as ESP-IQ FACT.
- Continuous spectrum-analyzer product claims.

## Existing SoT (cited, not re-minted)

| Source | Relevant FACT / limit |
|--------|------------------------|
| A-2026-121 `C-IQ-002…005`, `C-IQ-008` | S3 dump regs, CAP16 packing, rates, lab CAP on `.88` |
| A-2026-121 BUFFER-SAMPLING / IQ-FORMAT | 16380 words; 80/40/16 MS/s; (I,−Q) int8 |
| A-2026-125 Phase 4 | Relative FFT axis ±Fs/2; no abs RF/dBm; DC / I/Q imbalance characterized |
| esp-iq Phase 7 CW-03 | Relative mapping `f_bb ≈ (TX−RX)×1e6` for −30/−20/−10/+20 MHz, error 0 |
| esp-iq Phase 10 | NCO tones 0.5–5 MHz; error mean −2.93 kHz; R²≈1; IRR ~25–40 dB |
| A-2026-126 `C-AN-002`, `C-AN-006` | No continuous 80 MS/s host stream; no calibrated dBm/Hz in Analyzer |

## Repository Forensics — ESP-IQ / CAP16 path

```text
RF antenna
  → ESP32-S3 LNA/mixer/filter/ADC (PHY)
  → undocumented dump engine (ctrl 0x60033d5c, lane 0x60033d90, SRAM owner 0x600c101c)
  → IQ_BUFFER @ 0x3fcd0000 (max 16380 × 32-bit)
  → pack CAP16: upper 8 bits I/Q → wire (I, −Q) int8
  → SerialLab USB and/or IQTX TCP :8745
  → host decode → complex → FFT / PHY tools
```

| Property | Value | Epistemic |
|----------|-------|-----------|
| Sample rates | divider 0→80 MS/s, 1→40, 6→16; HW bits 15/16; no SW resample | FACT code (`receiver.c` comment: B210-verified clocks) |
| Sample format | 10-bit I/Q + gain in dump word; CAP16 = MSBs → int8 | FACT |
| Interleave | one complex sample per word / 2 bytes CAP16 | FACT |
| Default analog LPF | `rx_filter = -1` (PHY AUTO) in esp-sdr; esp-iq adapter does not force LPF | FACT code; **effective −3 dB on .88 = UNKNOWN without LPF? measure** |
| S3 LPF curve (upstream) | approx 13–69 MHz two-sided noise width | FACT upstream `rx_bandwidth.h` (not our MEASURED curve) |
| Center freq | Wi-Fi channel MHz via `set_chanfreq`; IQCAP `center_frequency_hz` is metadata | FACT |
| Capture length | 256…16380; duration ≈ N/Fs | FACT |
| Trigger | command snapshot; no proven on-chip pretrigger ring | FACT (A-126) |

## External repository forensics

See [`EXTERNAL-REFS.md`](EXTERNAL-REFS.md). Primary: ESPARGOS/esp-sdr@`3ab3b65`. Foreign capabilities are **not** ESP-IQ FACTs.

## Methodology

1. Desk: cite A-121…126 + esp-sdr docs/code + Phase 4/7/10.
2. Lab 2026-11-30: `.88` SerialLab CAP16 + `.89` NCO-IQ-TX HOLD tones; SoftAP energy probe.
3. Gates for **trusted** (A-127): exclude RMS≥170; |f_meas−f_exp| median ≤ 50 kHz; IRR median ≥ 20 dB; ≥2 clean reps; clean lock-rate ≥ 0.5.
4. Distinguish time-domain length from instantaneous span.

## Experiments

### E1 — Prior Phase-7 CW mapping (referenced)

| RF Offset (TX−RX) | Measured BB | Error | Status |
|-------------------|-------------|-------|--------|
| −30 MHz | −30.000000 MHz | 0 | FACT |
| −20 MHz | −20.000000 MHz | 0 | FACT |
| −10 MHz | −10.000000 MHz | 0 | FACT |
| 0 (matched) | near-DC messy | — | contaminated |
| +20 MHz | +20.000000 MHz | 0 | FACT |

Evidence: esp-iq `docs/PHASE7-CW-LOOPBACK.md`, `docs/evidence/phase7/cw-loopback/cw_loopback_summary.json` → `EVID-RX-P7-CWMAP`.

### E2 — Prior Phase-10 NCO 0.5–5 MHz (referenced)

Error mean −2.93 kHz, σ 5.22 kHz, R² 0.999995. Absolute RF UNKNOWN. → `EVID-RX-P10-NCO`.

### E3 — A-127 NCO clean-amp sweep (executed 2026-11-30)

| Item | Value |
|------|-------|
| RX | `.88` esp-iq 0.3.0, CAP16 8192 @ rate 0 (80 MS/s), FREQ 2412, `/dev/ttyACM0` SerialLab |
| TX | `.89` `nco_iq_tx` 0.1.0-phase9, RATE 40, NCO clear, amp **120**, HOLD 400 ms, `/dev/ttyACM2` @ 2 Mbaud |
| esp-iq commit | `ac53c91` |
| esp-sdr pin | `3ab3b65` |

Selected clean locks (amp 120, RMS\<170, \|err\|≤50 kHz): **−1, +5, +10, +12, +15 MHz** (candidates). **±18 MHz** clean but **mapping fail** (wrong peak). Many mid-negative points starved by saturation (n_clean\<2).

Artefacts: `lab/2026-11-30-span/span40_clean_summary.json`, `amp_probe_10mhz.json`, `A127_VERDICT.json`.

### E4 — SoftAP edge (executed)

Classic SoftAP ON/OFF at ch 1/3/6/11/13 vs RX 2442. Peak-lock to expected BB **not** achieved this session (saturation / broadband energy). Treated as **inconclusive** for trusted span — does not overturn Phase-7 CW FACTS. → `EVID-RX-A127-SOFTAP`.

### E5 — Capture length vs span

Phase 7: 4096 / 8192 / 16380 keep −30 MHz peak; longer N does not widen instantaneous bandwidth. → `EVID-RX-P7-LENGTH`.

### E6 — Rate codes (desk + partial lab)

Digital span halves with Fs (80→40→16). First A-127 rate-ladder attempt dominated by saturation; Nyquist math remains FACT. Instantaneous span ≠ capture duration.

## Results — layer stack

| Layer | Value | Status |
|-------|-------|--------|
| Nominal Fs | 80 / 40 / 16 MS/s | FACT |
| Digital capture BW | ±40 / ±20 / ±8 MHz | FACT math |
| Observed spectral span | CW −30…+20 MHz; NCO 0.5…5 (+ A-127 +15) | FACT relative |
| Usable span | clean frames only; exclude RMS≥170; avoid matched-DC | FACT limits |
| **Trusted analysis span** | **±5 MHz** | **FACT** |
| Extended location-only | −30…+20 MHz CW | FACT location ≠ trusted |
| ±40 MHz trusted | — | **REJECTED** |

## Claims

See [`claims.yaml`](claims.yaml) (`C-RX-001` …).

## Evidence

See [`evidence.md`](evidence.md).

## Negative Evidence

- A-127 NCO **±18 MHz**: clean RMS but wrong peak → mapping **not** trusted.
- Saturated frames (RMS≈179.6): dominant near-DC garbage; must not enter Analyzer truth.
- SoftAP edge peak-lock fail this session.
- Matched TX=RX near DC: Phase-7 mapping degraded.
- Absolute RF / dBm still absent.
- Board-to-board RX variation: **not** measured (single `.88`).

## Open Questions

1. Effective on-device LPF −3 dB on `.88` under esp-iq AUTO (needs `LPF?` / forced BANDWIDTH sweep).
2. Contiguous negative-side NCO trust beyond −1 MHz under low-saturation conditions.
3. Positive extension +5…+15 MHz as full trusted (IRR ok this session) vs keep core ±5 until more reps.
4. RTL-SDR cross-receiver verification (architecture follow-on).
5. RATE 80 NCO TX near ±35…38 MHz (session failed / saturated).

## Limitations

- Relative BB only; LO absolute UNKNOWN.
- One RX board; TX path is lab NCO/TXTONE, not a calibrated generator.
- Ambient Wi-Fi can saturate CAP16.
- SoftAP is not a CW tone.

## Architecture Impact (ESP32.esp-iq)

| Area | Consequence |
|------|-------------|
| RX firmware | No CAP16 format change required for span trust. Optional: expose LPF/BANDWIDTH + saturation flag. |
| Capture API | Persist `sample_rate_hz`, `center_frequency_hz` (metadata), `rate_code`, `n`, CRC, and **quality flags** (RMS, saturated). |
| Analyzer | Draw **trusted ±5 MHz** guide; outside = “observed / untrusted”. Never label full ±Fs/2 as calibrated. |
| Spectrum / Waterfall | Grey or hatch \|f\| > trusted; still show raw FFT. |
| Decoder | BLE 1M / GFSK assume energy near LO (adv channels); do not claim wideband decode across full Nyquist. |
| Replay | Keep rate + N + tune metadata bit-exact with CAP16 payload. |
| Cross-receiver | Later RTL-SDR compare for tones inside/outside ±5 MHz. |

## Next Step

**A-2026-128 TX capability** (Wave 1 parallel sibling), then Zigbee / Ambient BLE. Optionally deepen LPF/negative-side RX before Measurement Model (A-2026-131).

## Exit Criteria

Met for scoped trusted-span determination; PARTIAL because Nyquist-edge trust, LPF MEASURED on `.88`, SoftAP edge, and board-B remain open — documented as UNKNOWN/REJECTED rather than invented.
