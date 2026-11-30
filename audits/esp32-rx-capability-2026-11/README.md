# A-2026-127 — ESP32-S3 Effective RX Analysis Bandwidth

```yaml
id: esp32-rx-capability-2026-11
audit_id: A-2026-127
title: ESP32-S3 Effective RX Analysis Bandwidth
project_id: esp32-esp-iq
started: 2026-11-30
ended: 2026-11-30
status: closed
profile: lab-tool
environment: lab
standard_version: "0.7.2"
capability_chain: RX
phase: "14 / ESP-IQ Capability Chain"
technologies:
  - esp32-undoc-iq-rx
  - sdr-spectrum-fft
related_audits:
  - esp32-raw-iq-modem-capture-2026-11
  - esp32-raw-iq-ble-phy-2026-11
  - esp32-s3-tx-phy-2026-11
  - esp32-iq-capture-2026-11
  - esp32-esp-iq-2026-11
  - esp32-iq-analyzer-2026-11
upstream_pins:
  ESPARGOS/esp-sdr: "3ab3b65bb62f2d9427ee33c2c3b627427e729294"
  ESP32.esp-iq: "ac53c91"
reuse_outcomes:
  reused:
    - A-2026-121 CAP16 / BUFFER-SAMPLING / IQ-FORMAT
    - A-2026-125 Phase 4/7/10 frequency & quality evidence
    - esp-iq tools cw_loopback / nco_iq_loopback / iq_quality
  new:
    - C-RX-* trusted-span layer model
    - lab/2026-11-30-span NCO clean-amp sweep
  not_helped:
    - SoftAP edge peak-lock this session (saturation / no CW)
  process: >
    Remap plan-label A-126 RX → A-2026-127 (A-2026-126 already Architecture).
    Do not re-declare prior FACTS as new Evidence; cite them.
  decisions_touched:
    - trusted-span-ne-nyquist
    - saturated-frames-excluded
    - relative-bb-not-absolute-rf
```

## Leitfrage

Welchen simultanen, praktisch nutzbaren und reproduzierbar analysierbaren Frequenzausschnitt im 2,4‑GHz-Band kann der aktuelle ESP32-S3/CAP16-RX-Pfad tatsächlich erfassen?

## Verdict

**PARTIAL / scoped PASS on core span.**

| Layer | Result |
|-------|--------|
| Nominal sample rate | **FACT** 80 / 40 / 16 MS/s |
| Digital capture bandwidth | **FACT** ±40 / ±20 / ±8 MHz (= ±Fs/2) |
| Observed spectral span (relative BB) | **FACT** CW −30…+20 MHz (Phase 7); NCO 0.5…5 MHz (Phase 10) |
| Usable measurement span | **FACT limits** — exclude RMS≥170; near-DC matched tune contaminated |
| **Trusted analysis span** | **±5 MHz** (relative BB, clean frames) — **FACT** |
| Full ±40 MHz as trusted | **REJECTED** |
| Absolute RF Hz / dBm | **UNKNOWN** |

Primary document: [`REPORT.md`](REPORT.md) · Claims: [`claims.yaml`](claims.yaml) · Evidence: [`evidence.md`](evidence.md) · Lab: [`lab/2026-11-30-span/`](lab/2026-11-30-span/).

## Exit checklist

- [x] SoT A-121…126 checked
- [x] CAP16/RX path forensics
- [x] ESPARGOS/esp-sdr forensics
- [x] External refs screened
- [x] Frequency mapping (Phase 7/10 + A-127 lab)
- [x] DC / image / amplitude / repeatability
- [x] Capture-mode length vs span
- [x] Claims + negative evidence
- [x] Trusted span determined
- [x] Architecture impact
- [x] Index regenerate + commit/push

## Lessons

- Never equate digital Nyquist (±Fs/2) with Analyzer-trusted span.
- Always gate CAP16 analysis on saturation (RMS≥170) before peak claims.
- Prefer citing Phase-7/10 FACTs over re-minting duplicate Evidence-IDs.
- SoftAP energy ≠ CW mapping; inconclusive edge tests must not erase prior CW FACTs.
