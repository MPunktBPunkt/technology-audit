# Audit Campaign: esp32-raw-iq-ble-phy-2026-11

```yaml
id: esp32-raw-iq-ble-phy-2026-11
audit_id: A-2026-122
project_id: espargos-espsdr
started: 2026-11-29
ended: null
status: active
profile: lab-tool
environment: lab
standard_version: "0.7.2"
standard_gaps: []
technologies:
  - esp32-undoc-iq-rx
related_audits:
  - esp32-raw-iq-modem-capture-2026-11
upstream_pins:
  ESPARGOS/esp-sdr: "3ab3b65bb62f2d9427ee33c2c3b627427e729294"
  greatscottgadgets/libbtbb: "shallow-desk-2026-11-29"
  greatscottgadgets/gr-bluetooth: "shallow-desk-2026-11-29 (archived upstream)"
  bastibl/gr-ieee802-11: "shallow-desk-2026-11-29"
  josephnef/sdr2wifi: "shallow-desk-2026-11-29"
  ESPARGOS/SoapyESPSDR: "shallow-desk-2026-11-29"
  z2labs/esp-sdr-bridge: "shallow-desk-2026-11-29"
reuse_outcomes:
  reused:
    - esp32-undoc-iq-rx
    - methods/esp32-modem-dump-capture.md
  new: []
  not_helped: []
  process: >
    Follow-on to A-2026-121: reuse-first path from proven S3 Raw-I/Q to
    CRC-valid BLE 1M packets. No greenfield PHY until reuse gaps are FACT.
  decisions_touched:
    - reuse-before-phy-rewrite
    - ble-1m-only-first
    - snapshot-window-vs-packet-duration
    - iqs-rate-insufficient-for-ble-1m
```

## Ziel

**Leitfrage:** Wie wenig eigene Software brauchen wir, um aus dem in **A-2026-121** bewiesenen ESP32-S3-Raw-I/Q-Pfad einen **reproduzierbaren BLE-1M (GFSK) Packet-Evidence-Pfad** (CRC-valid) zu machen?

## Abgrenzung zu A-2026-121

| | A-2026-121 | A-2026-122 |
|--|------------|------------|
| Frage | RF → Raw I/Q (+ SPEC) | Raw I/Q → PHY → Packet |
| Claims | `C-IQ-008`, `C-IQ-011` = FACT | `C-PHY-*` (noch nicht FACT) |
| Out | BLE decode | Wi‑Fi OFDM PoC, BLE 2M/Coded, BR/EDR deep |

## Scope

| In | Out |
|----|-----|
| Reuse landscape + code forensics | Eigenen BLE-PHY schreiben vor Gap-FACT |
| Input compatibility vs A-2026-121 CAP16 | Real RF decode before synthetic path |
| Normalizer design | Wi‑Fi lab PoC |
| Synthetic BLE 1M (later phase) | HCI correlation before CRC PoC |
| Controlled BLE capture + correlation (later) | Continuous 80 MS/s host myth |

## Exit-Kriterien

| # | Kriterium | Status |
|---|-----------|--------|
| 1 | SOURCE-MATRIX + INPUT-COMPATIBILITY (epistemic tags) | Teil (Desk) |
| 2 | IQ characterization from A-2026-121 artefacts | Teil |
| 3 | Reuse assessment A–E for BLE 1M | Teil |
| 4 | Normalizer design (no decoder yet) | **done** (+ lab impl) |
| 5 | Synthetic BLE → candidate decoder | **PASS** |
| 6 | Real S3 capture → CRC-valid BLE 1M (≥3) | **AA FACT; CRC not yet** — STOP `845c9be` |
| 6B | Post-AA timing/CFO forensics (no new RF) | **done** — no CRC; sync-only REJECTED |
| 7 | Ground-truth vs bt-analyzer / HCI | offen |
| 8 | Snapshot vs continuous decision FACT | Teil (Desk math) |
| 9 | `ta-assist index` | nach Scaffold |

## Kill / Stop

| # | Regel |
|---|--------|
| 1 | Do not rewrite PHY if reusable path covers BLE 1M after adapter |
| 2 | Fix ESP-SDR → Normalizer before blaming decoder |
| 3 | IQS ≤250 kS/s must not be assumed sufficient for BLE 1M |

## Artefakte

| File | Role |
|------|------|
| [`evidence.md`](evidence.md) | Evidence IDs |
| [`claims.yaml`](claims.yaml) | `C-PHY-001`… |
| [`SOURCE-MATRIX.md`](SOURCE-MATRIX.md) | Sources |
| [`INPUT-COMPATIBILITY.md`](INPUT-COMPATIBILITY.md) | Matrix |
| [`IQ-FORMAT.md`](IQ-FORMAT.md) | CAP16 characterization |
| [`PHY-REUSE-ASSESSMENT.md`](PHY-REUSE-ASSESSMENT.md) | A–E effort |
| [`NORMALIZER-DESIGN.md`](NORMALIZER-DESIGN.md) | Adapter contract |
| [`SYNTHETIC-BLE-RESULT.md`](SYNTHETIC-BLE-RESULT.md) | Phase 5 PASS |
| [`REAL-RF-RESULT.md`](REAL-RF-RESULT.md) | Phase 6 AA / no CRC |
| [`PHASE6B-POST-AA.md`](PHASE6B-POST-AA.md) | Phase 6B post-AA forensics |
| [`lab/2026-11-29-synthetic/`](lab/2026-11-29-synthetic/) | Repro runner + vectors |
| [`lab/2026-11-29-real-rf/`](lab/2026-11-29-real-rf/) | Real CAP + decode |
| [`REPORT.md`](REPORT.md) | Rolling report |

Prior SoT: [`../esp32-raw-iq-modem-capture-2026-11/`](../esp32-raw-iq-modem-capture-2026-11/).
