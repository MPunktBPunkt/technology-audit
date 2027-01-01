# CDS audit generators

## Scripts

| Script | Role |
|--------|------|
| `generate_cds_capability_matrix.py` | Regenerate `cds-capability-matrix.json` + `inventory-stats.json` from iDriveLab `cds-property-catalog.json` |
| `validate_cds_capability_matrix.py` | Assert `F20-MEASURED` ↔ `measured_class=VALUE` only |

Run after catalog pin changes:

```bash
python3 generate_cds_capability_matrix.py
python3 validate_cds_capability_matrix.py
```

## `f20` grading (2027-01 fix)

Do **not** map `measuredOutcome=RESPONSE` alone to `F20-MEASURED`. Use catalog `measuredClass`:

| measuredClass | Matrix `f20` |
|---------------|----------------|
| VALUE | F20-MEASURED |
| ERROR | F20-ERROR-RESPONSE |
| SENTINEL | F20-SENTINEL |
| EMPTY | F20-EMPTY-RESPONSE |

Wire total (`summary.f20_wire_response`, typically **181**) includes ERROR/SENTINEL/EMPTY.

## Cross-audit generator review (2027-01-01)

Searched `audits/*/tools/*.py` for pauschale `F20-MEASURED` assignment:

| Audit | Generator | F20 logic | Risk |
|-------|-----------|-----------|------|
| **A-2026-200 CDS** | `generate_cds_capability_matrix.py` | `measuredClass`-aware (fixed) | was: RESPONSE-only |
| **A-2026-202 Etch** | `build_etch_inventory.py` | jsonl method name ∈ Kit symbol set | OK — no CDS class conflation |
| **A-2026-203 AV** | `build_av_audit.py` | same jsonl harvest for `av_*` | OK — explicit symbol list |
| **A-2026-201 AM** | *(none)* | `am-api-matrix.json` hand-maintained | N/A |

Etch/AV classifies **RPC presence in captures**, not semantic payload quality — appropriate for those audits. Only CDS merges a **property value quality** dimension (`measuredClass`) and must keep it separate from wire RESPONSE count.