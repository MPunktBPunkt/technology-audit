# A-2026-130 Report — Ambient BLE Decode Gap

```yaml
audit_id: A-2026-130
status: PARTIAL
executed: YES
date: 2026-11-30
```

## Status

PARTIAL — Controlled BLE decode remains FACT; ambient full CRC remains open. New ambient multi-tune CAP16 session is **saturation-dominated** (22/140 non-sat).

## Scope

Clarify controlled vs ambient BLE decode pipeline failure modes; relate to A-127 trusted span.

## Existing Evidence

- Phase 12 / `C-PHY-015…020`: controlled GFSK CRC FACT
- Phase 13 ambient: 480 snaps → 0 AA; `C-PHY-022` HYPOTHESIS
- Phase 6 ambient: AA FACT historically, CRC not shown
- A-127: trusted ±5 MHz

## New Evidence

`lab/2026-11-30-ambient/ambient_summary.json`: 7 tunes × 20 CAP16 @ 16 MS/s / 16380.

| Tune MHz | n | n_sat | rms_mean |
|----------|---|-------|----------|
| 2412 | 20 | 16 | ~146 |
| 2422 | 20 | 17 | ~160 |
| 2432 | 20 | 18 | ~162 |
| 2442 | 20 | 19 | ~169 |
| 2462 | 20 | 20 | ~177 |
| 2472 | 20 | 17 | ~153 |
| 2484 | 20 | 11 | ~109 |

Non-sat fraction ≈ 15.7%. AA/CRC not re-demodulated this session (cite Phase 13).

## Pipeline

| Step | Controlled | Ambient |
|------|------------|---------|
| RF → IQ CAP16 | works | works but often saturated |
| Freq localization | known TX/LO | unknown / multi-source |
| Band selection | fixed | Wi-Fi-grid tune ≠ BLE adv exact |
| AGC / amplitude | gated | RMS≥170 common FAIL |
| Packet detect | HOLD/retry | no pretrigger; empty class high |
| GFSK demod | FACT | UNKNOWN / fail prior |
| AA | FACT | Phase13 0; Phase6 rare |
| CRC / payload | FACT | not proven |

## Controlled BLE

Detection: FACT · Demodulation: FACT · CRC: FACT · Payload: FACT · Frequency range: near tuned LO within trusted ±5 MHz · SNR: lab sufficient · Capture: HOLD+CAP16 @ 16 MS/s, retries.

## Ambient BLE

Detection: PARTIAL/rare · Demodulation: not proven · CRC: HYPOTHESIS open · Payload: UNKNOWN · Failure modes: saturation, collisions, timing/CFO, whitening/CRCInit search cost, no HW pretrigger, Wi-Fi-grid tune granularity · Required: cleaner RF / gain control, longer armed burst-loop, maybe matched filter / CAP20, denser channel strategy.

## CONTROLLED → AMBIENT GAP

Not “BLE goes not”. Gap = unknown emitters + AGC saturation + trigger/timing + search dimensionality; **not** primarily A-127 ±5 MHz span (BLE channel ≪ 10 MHz trusted).

## Claims

`C-AMB-*` in claims.yaml.

## Architecture Impact

Analyzer BLE decoder: default **controlled/EXPERIMENTAL ambient**. Show saturation flag; do not claim ambient CRC. Keep “near-LO” wording = relative to tune + trusted span.

## Next Dependency

A-2026-131 Measurement Model.
