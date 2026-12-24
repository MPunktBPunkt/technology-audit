# A-2026-130 — Ambient BLE Decode Gap

```yaml
id: esp32-ambient-ble-gap-2026-11
audit_id: A-2026-130
title: Ambient BLE Decode Gap
project_id: esp32-esp-iq
started: 2026-11-30
ended: 2026-11-30
status: closed
profile: lab-tool
environment: lab
standard_version: "0.7.2"
related_audits:
  - esp32-raw-iq-ble-phy-2026-11
  - esp32-rx-capability-2026-11
  - esp32-tx-capability-2026-11
```

## Verdict

**PARTIAL** (EXECUTED=YES) — Gap is **CONTROLLED → AMBIENT**, not “BLE impossible”.

| | Controlled (Phase 12/13) | Ambient (Phase 6/13 + A-130) |
|--|-------------------------|------------------------------|
| Detection / AA | FACT | rare / 0 in Phase13 dense; A-130 sat-dominated |
| Demod + CRC | FACT | not proven (`C-PHY-022` HYPOTHESIS) |
| Payload | FACT | UNKNOWN |
| Primary blockers | empty_capture class | saturation, unknown timing, collisions, no pretrigger, energy/AGC |

“Near-LO” means decode assumes energy inside tuned channel / trusted ±5 MHz — **BLE ~1 MHz BW is not the A-127 bandwidth gap**.

See [`REPORT.md`](REPORT.md).
