# A-2026-128 Report — TX Capability / Programmable Waveform Scope

```yaml
audit_id: A-2026-128
status: PARTIAL
date: 2026-11-30
executed: YES
```

## Status

PARTIAL — Waveform scope closed for proven class; arbitrary-IQ fidelity suite and hop/O-QPSK RF remain open. Existing A-2026-123 / Phase 7–12 FACTs are authoritative; 2026-11-30 lab corroborates under heavy AGC saturation.

## Scope

In: ESP-IQ lab TX paths (Wi-Fi TXTONE, NCO Raw-IQ HOLD, GFSK BLE vectors) measured via independent `.88` CAP16.  
Out: Polar TX elevation (still HYPOTHESIS); legal EIRP; absolute Hz/dBm; Zigbee (A-129).

## Existing Evidence (cited)

| Layer | Claim / Evidence | Status |
|-------|------------------|--------|
| GENERATED | IQ10 pack / `iq_tx_load` | FACT code (C-TX-004/006) |
| EMITTED+MEASURED | TXTONE CW → CAP16 peak | FACT C-TX-002/003 Phase 7 |
| EMITTED+MEASURED | NCO tones ±Δf, amp, phase, re-HOLD | FACT C-TX-005/009/014 Phase 9/10 |
| DEMODULATED | GFSK BLE 1M CRC E2E | FACT C-PHY-015/018 Phase 12 |
| REJECTED | Continuous new-sample stream | C-TX-015 / Phase 11 |

## New Evidence

Lab `lab/2026-11-30-waveform/waveform_matrix.json` on `.89` nco_iq_tx → `.88` CAP16:

- Tone locks observed at +1/+5/+2 MHz (clean frames); many reps saturated (RMS≈179) → near-DC false peaks.
- Two-tone case: one clean capture peaked ~2 MHz (partial RF structure).
- GFSK vector reload: RF energy / non-sat frame seen; CRC not re-run (cite Phase 12).
- SoftAP remains Wi-Fi energy source (not CW tone).

## Methods

Layer discipline: GENERATED → TRANSFERRED → EMITTED → MEASURED → DEMODULATED.  
Independent RX = CAP16 SerialLab (not TX self-report). Saturation gate RMS≥170 (A-127/Phase 7).

## Measurements

| Test | Result |
|------|--------|
| CW / tone | FACT (Phase 7/9/10 + A-128 locks) |
| f0±Δf | FACT 0.5–5 MHz Phase 10; A-128 sporadic under sat |
| Amp / phase | FACT Phase 10; A-128 partial |
| 2-FSK | Buffer YES; RF MEASURED incomplete this session → INFERENCE |
| GFSK | FACT Phase 12 DEMODULATED |
| Arbitrary IQ | Code YES; RF fidelity suite incomplete → INFERENCE |

## Capability Matrix

See README table / `lab/.../capability_matrix.json`.

## TX Class Decision

**programmable narrowband IQ burst transmitter**

Not elevated to unrestricted “arbitrary IQ transmitter” (missing multi-modulation RF fidelity + continuous). Stronger than “experimental burst modulator only” because GFSK CRC E2E is FACT.

## Claims

`C-WFM-001`… in `claims.yaml`.

## UNKNOWN

- Hop sequence RF gate
- O-QPSK RF (→ A-129)
- Calibrated TX power / absolute Hz
- 2-FSK symbol demodulation

## REJECTED

- Continuous 80 Msps new-sample TX stream
- Equating code `iq_tx_load` alone with RF EMITTED
- Polar TX as FACT (remains HYPOTHESIS C-TX-001)

## Limitations

Single TX board `.89`; OTA near-field; ambient Wi-Fi saturates RX; no SA/dBm.

## Architecture Impact

Analyzer/Decoder may offer: CW/tone markers, controlled GFSK BLE replay tools. Must label arbitrary IQ / 2-FSK as experimental. TX UI must expose HOLD/burst semantics, not continuous SDR TX.

## Next Dependency

A-2026-129 Zigbee feasibility (uses TX class + RX span).
