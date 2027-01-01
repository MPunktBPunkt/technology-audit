# A-2026-202 — BMW Etch service inventory (Jan 2027)

```yaml
id: bmw-etch-service-inventory-2027-01
audit_id: A-2026-202
title: Complete BMWRemoting Etch service inventory vs BCA, OSS, and F20 captures
project_id: idrivelab
profile: desk-forensics
environment: mixed
started: 2027-01-01
ended: 2027-01-01
status: closed
standard_version: "0.7.2"
technologies:
  - bmw-etch-rpc
  - bmw-bcl
  - bmw-sas-auth
  - bmw-rhmi
  - bmw-cds
related_audits:
  - bmw-cds-complete-2027-01
  - bmw-am-complete-2027-01
  - bmw-connected-analysis-coverage-2026-12
  - f20-rhmi-deep-audit-2026-12
  - f20-sas-wire-dec-2026-idrivelab-gap
source_pins:
  technology_audit: 26a6fe140a55745b943f305edffb19afaf9fa38c
  bmw_connected_analysis: 9e96ac644c75e4949ebecc253e433d028efb4a91
  aaidrive: 252342d8fed9fea259bf6f11db36367e09064aa7
  idrive_connect_addons: 270032dac044140aafd59ad91723040bd326b232
  idrive_connect_kit: 95492b06d43c06c7b7f322001c4dc636c2cecf28
  idrivelab_corpus: 0ab74b0a09921de710c0ce467524206ce7500632
f20_capture_corpus: iDriveLab docs/examples (f20-field-20261230-aaidrive-hu-captures + reference-sessions)
note: >
  Single Etch service BMWRemoting; eight logical RPC domains by method prefix.
  F20-NOT-CAPTURED ≠ unsupported. Regenerate JSON via tools/build_etch_inventory.py.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Question

Which BMW Etch services/methods exist in Kit, which are documented and used in open source, and which are **F20-MEASURED** in our capture corpus?

## Evidence model

`FACT` · `SOURCE-DOCUMENTATION` · `SOURCE-CODE` · `F20-MEASURED` · `LAB-MEASURED` · `F20-NOT-CAPTURED` · `INFERENCE` · `UNKNOWN` · `REJECTED`

Never equate Kit definition or AAIdrive usage with F20 support.

## Results (generated)

| Metric | Value |
|--------|------:|
| Etch interfaces | **1** (`BMWRemoting`) |
| Logical services (prefix domains) | **8** |
| Symbols (methods + HU callbacks) | **66** |
| APP→HU methods | **56** |
| HU→APP callbacks | **10** |
| Symbols with AAIdrive source usage | **31** |
| Symbols with Addons usage | **subset** (Screen Mirror: AM/RHMI/CDS/SAS) |
| Symbols **F20-MEASURED** | **30** |
| Services with any F20 observation | **6** (SAS, VER, CDS, AM, RHMI, AV) |
| Services **F20-NOT-CAPTURED** | **2** (INFO, MAP) |
| Unknown F20 method strings | **1** (`rhmi_setResourceCached` → Kit helper) |
| Discrepancy classes documented | **7** ([DISCREPANCIES.md](DISCREPANCIES.md)) |

## Well-researched (cross-audit)

| Service | Detail audit |
|---------|----------------|
| CDS | [A-2026-200](../bmw-cds-complete-2027-01/README.md) |
| AM | [A-2026-201](../bmw-am-complete-2027-01/README.md) — **9** Kit symbols (8 methods + `am_onAppEvent`; see `am-api-matrix.json`) |
| RHMI | [A-2026-207](../bmw-rhmi-complete-2027-01/README.md) (raw sessions: [A-2026-198](../f20-rhmi-deep-audit-2026-12/README.md)) |
| SAS | [A-2026-208](../bmw-sas-complete-2027-01/README.md) (F20 wire gap: [A-2026-186](../f20-sas-wire-dec-2026-idrivelab-gap/README.md)) |
| AV | [A-2026-203](../bmw-av-multimedia-2027-01/README.md) |
| INFO | [A-2026-204](../bmw-info-complete-2027-01/README.md) |
| MAP | [A-2026-205](../bmw-map-complete-2027-01/README.md) |
| VER | [A-2026-206](../bmw-ver-complete-2027-01/README.md) |

## Symbol completeness (2027-01-01)

Kit `BMWRemoting.etch` @ `95492b06` re-read for `info_*`, `ver_*`, `map_*`: **no extra symbols** vs this inventory (**66** total). Detail: A-2026-204/205/206 README § Teil 0.

## Artifacts

| File | Role |
|------|------|
| [etch-service-inventory.json](etch-service-inventory.json) | Per-service rollup |
| [etch-api-matrix.json](etch-api-matrix.json) | Per-symbol evidence |
| [ETCH-SERVICE-MATRIX.md](ETCH-SERVICE-MATRIX.md) | Human summary |
| [F20-COVERAGE-MATRIX.md](F20-COVERAGE-MATRIX.md) | Seen vs semantics |
| [ARCHITECTURE.md](ARCHITECTURE.md) | Transport → services |
| [UNKNOWN-ETCH-CALLS.md](UNKNOWN-ETCH-CALLS.md) | Orphan RPC names |

## Next audits (priority)

| Pri | Candidate |
|-----|-----------|
| **P0** | **AV complete** — F20 Spotify/Audible/YouTube + `av_*` callbacks |
| **P0** | INFO / `info_getSystemInfo` field probe |
| **P1** | MAP / `map_*` import-overlay (AAIdrive MapApp) |
| **P1** | CDS write + `cds_setProperty*` F20 (see A-2026-200) |
| **P2** | `am_show*` hints on any OEM app |

## Tooling

```bash
python3 audits/bmw-etch-service-inventory-2027-01/tools/build_etch_inventory.py
python3 audits/bmw-etch-service-inventory-2027-01/tools/validate_inventory.py
```

## Exit-Kriterien

| # | Kriterium | Status |
|---|-----------|--------|
| 1 | Full `BMWRemoting.etch` parsed | met |
| 2 | All methods/events in API matrix | met (66) |
| 3 | BCA cross-check | met |
| 4 | AAIdrive / Addons / iDriveLab grep | met |
| 5 | F20 JSONL corpus harvested | met |
| 6 | Unknown calls report | met |
| 7 | AM/CDS/RHMI linked to detail audits | met |
| 8 | AV separately assessed | met |
| 9 | Validate script passes | met |
| 10 | No secrets in tree | met |

## Lessons

- The entire connected API lives in **one** Etch service file — “unknown service” means **prefix domain**, not missing interface.
- **MAP** and **INFO** are the only domains with zero F20 symbol hits in the corpus; they are the highest-yield **unexplored** Etch areas.
- Loggers may name **Kit helpers** (`rhmi_setResourceCached`); classify via [DISCREPANCIES.md](DISCREPANCIES.md).