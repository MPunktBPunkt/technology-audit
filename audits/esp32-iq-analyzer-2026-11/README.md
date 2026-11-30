# A-2026-126 — ESP32 IQ Analyzer architecture (Phase 14)

```yaml
audit_id: A-2026-126
title: ESP32 IQ Analyzer — VSA-inspired host architecture
status: architecture
product_repo: ESP32.esp-iq
date: 2026-11-30
```

## Purpose

Specify how CAP16/IQCAP/GFSK/BLE FACT stacks become an extensible software-defined RF analyzer (Spectrum → Waterfall → I/Q → Demod → Protocol → Forensics) without claiming continuous SDR or calibrated power.

## SoT in product repo

- `docs/PHASE14-IQ-ANALYZER-ARCHITECTURE.md`
- `docs/PHASE14-UI-DESIGN.md`
- `docs/PHASE14-TRIGGER-ARCHITECTURE.md`
- `docs/PHASE14-DATA-MODEL.md`
- `docs/PHASE14-ROADMAP.md`
- `docs/PHASE15-LIVE-IQ-ANALYZER.md`
- `docs/PHASE16-TRIGGER-AND-RF-FORENSICS.md`
- `docs/PHASE17A-MEASUREMENT-AND-SPECTRUM.md`
- `docs/evidence/phase14/`
- `docs/evidence/phase15/`
- `docs/evidence/phase16/`
- `docs/evidence/phase17a/`
- `host/analyzer/` (Capture / Trust / Analyzer Core / TriggerEngine / Characterization)
- `host/analyzer-web/` (Live + offline + Burst Explorer / Timeline / Spectrum foundation)

## Related audits

A-2026-121 … A-2026-125 (capture, BLE PHY, TX, IQCAP plan, esp-iq module).  
A-2026-127 (trusted span / saturation — referenced by Phase-15 trust gate).

## Follow-on capability chain

Architecture stays here (A-2026-126). Next campaigns (remapped IDs):

```text
A-2026-127 RX capability ──┬──► A-2026-129 Zigbee feasibility
                           └──► A-2026-130 Ambient BLE gap
A-2026-128 TX capability ──┘──► A-2026-129 / A-2026-130
         │
A-2026-127…130 ──► A-2026-131 Measurement Model ──► Phase 14 Analyzer impl
```

Prep prompt: [`artifacts/prompts/pilot-prep-esp-iq-capability-chain-20261130.md`](../../artifacts/prompts/pilot-prep-esp-iq-capability-chain-20261130.md).

**Capability chain:** A-127 PARTIAL (±5 MHz trust) · A-128 PARTIAL (narrowband IQ burst TX) · A-129 PARTIAL (Zigbee desk-only) · A-130 PARTIAL (ambient BLE gap) · A-131 PASS (measurement model). See [`../esp32-iq-measurement-model-2026-11/CHAIN-REPORT.md`](../esp32-iq-measurement-model-2026-11/CHAIN-REPORT.md).
