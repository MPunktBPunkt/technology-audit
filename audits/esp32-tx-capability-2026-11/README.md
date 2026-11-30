# A-2026-128 — TX Capability / Programmable Waveform Scope

```yaml
id: esp32-tx-capability-2026-11
audit_id: A-2026-128
title: TX Capability / Programmable Waveform Scope
project_id: esp32-esp-iq
started: 2026-11-30
ended: 2026-11-30
status: closed
profile: lab-tool
environment: lab
standard_version: "0.7.2"
capability_chain: TX
technologies:
  - esp32-polar-phy-tx
  - esp32-wifi-tone-tx
  - esp32-undoc-iq-rx
related_audits:
  - esp32-s3-tx-phy-2026-11
  - esp32-raw-iq-ble-phy-2026-11
  - esp32-esp-iq-2026-11
  - esp32-rx-capability-2026-11
upstream_pins:
  ESPARGOS/esp-sdr: "3ab3b65bb62f2d9427ee33c2c3b627427e729294"
  whstudio123/esp32-iq-tx: "via esp-iq lab/nco_iq_tx_idf"
```

## Leitfrage

Welche Waveform-Capabilities sind auf der realen ESP-IQ-Hardware (`.89` TX → `.88` CAP16) tatsächlich nachgewiesen — nicht nur als Code/Buffer?

## Verdict

**PARTIAL** (EXECUTED=YES) — TX class:

**programmable narrowband IQ burst transmitter**

| Capability | Code | Buffer | RF measured | Demodulated | Status |
|------------|------|--------|-------------|-------------|--------|
| CW / single tone | Y | Y | Y | n/a | FACT |
| ± frequency offset | Y | Y | Y | n/a | FACT |
| Amplitude steps | Y | Y | Y | n/a | FACT |
| Phase 0°/90° | Y | Y | Y | n/a | FACT |
| Burst IQ / re-HOLD | Y | Y | Y | n/a | FACT |
| GFSK BLE 1M | Y | Y | Y | Y | FACT |
| 2-FSK simple | Y | Y | PARTIAL | N | INFERENCE |
| Arbitrary IQ fidelity | Y | Y | PARTIAL | N | INFERENCE |
| Continuous stream | N | N | N | N | REJECTED |
| O-QPSK | ? | N | N | N | UNKNOWN → A-129 |

Primary: [`REPORT.md`](REPORT.md) · [`claims.yaml`](claims.yaml) · [`lab/2026-11-30-waveform/`](lab/2026-11-30-waveform/)

## Lessons

- Layers GENERATED≠EMITTED≠DEMODULATED must stay separated.
- Session saturation (RMS≥170) can starve new locks; prior Phase 9/10/12 FACTs remain SoT.
- Do not promote to “arbitrary IQ transmitter” without multi-waveform RF fidelity suite.
