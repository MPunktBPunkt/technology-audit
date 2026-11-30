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
- `docs/evidence/phase14/`
- `host/analyzer-web/` (V0 validation UI)

## Related audits

A-2026-121 … A-2026-125 (capture, BLE PHY, TX, IQCAP plan, esp-iq module).
