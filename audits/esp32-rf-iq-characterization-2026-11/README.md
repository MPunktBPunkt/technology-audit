# A-2026-133 — ESP32 RF/IQ Characterization (Known-Waveform Foundation)

```yaml
audit_id: A-2026-133
title: ESP32 RF/IQ path characterization via known IQ waveforms
status: evidence
product_repo: ESP32.esp-iq
date: 2026-11-30
```

## Purpose

Empirically characterize TX `.89` → RF → RX `.88` CAP16 → Analyzer using known CW / dual-tone / 16-QAM IQ waveforms, with optional RTL-SDR qualitative comparison. Does **not** claim absolute RF calibration, dBm, continuous streaming, or WLAN/BLE decode.

## SoT in product repo

- `docs/PHASE17B-RF-IQ-CHARACTERIZATION.md`
- `docs/evidence/phase17b/`
- `host/analyzer/waveforms/`
- `host/analyzer/vsa_known.py`
- `host/analyzer/rtl_compare.py`

## Related

A-2026-121…127 (capture/RX/TX facts). A-2026-126 analyzer architecture. A-2026-128 remains TX capability audit (ID not reused).

## Addendum 2026-11-30

RTL LXC passthrough + PPM **27** + qualitative CW compare PASS + TX Grenzfrequenzen ≈±15 MHz BB: see `ADDENDUM-RTL-PPM-GRENZ.md` and product `docs/evidence/phase17b/rtl/`.

## Addendum 2026-11-30 (CW RF amplitude)

Relative CW amplitude vs TX carrier labels 2412–2472 MHz (+ experimental 250 MHz coarse grid): `ADDENDUM-CW-RF-AMPLITUDE.md` · product `docs/PHASE17B-CW-RF-AMPLITUDE-RESPONSE.md`.

## Addendum 2026-11-30 (freq-limit verify)

Cross-check BB vs RF vs trust vs RTL PLL against A-127/128/133: `ADDENDUM-FREQ-LIMITS-VERIFY.md`.

## Addendum 2026-11-30 (TX RF coverage INTERIM)

Aborted Part-B sweep (WLAN interference); no independent TX_RF_CONFIRMED: `ADDENDUM-TX-RF-COVERAGE-INTERIM.md`.
