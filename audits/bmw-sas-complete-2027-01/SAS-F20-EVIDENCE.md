# SAS F20 evidence

Basis: [A-2026-202](../bmw-etch-service-inventory-2027-01/etch-service-inventory.json) `methodEvidence` and Dec 2026 capture harvest (sessions `20261216-*`, CAP-20261230-7T-*, A-2026-186 journals).

**Counts:** `f20_measured_count = 2`, `f20_not_captured_count = 3`.

## F20-MEASURED (2)

| Symbol | Captures (sample) | Partial audits |
|--------|-------------------|----------------|
| `sas_certificate` | CAP-20261230-7T-MIRROR-V3, CAP-20261230-7T-SPOTIFY, session-20261216-075256/080626 | connected-desk, field-crypto (B3 cert phase), A-2026-186 |
| `sas_login` | same corpus | same |

Observed sizes (A-2026-186, not re-embedding payloads): merged wire PKCS#7 ~6774 B accepted; challenge 16 B hex documented; login 512 B.

## F20-NOT-CAPTURED (3) — documented true gaps

| Symbol | Mentioned in partial audits? | OSS usage | Gap class |
|--------|------------------------------|-----------|-----------|
| `sas_crl` | **Yes** — [connected-sas-auth](../bmw-connected-sas-auth-2026-11-06/AUDIT-REPORT.md) IDL only; field **UNKNOWN** | **None** (Kit Etch only) | **IDL-only gap** |
| `sas_permission` | **Yes** — same report | **Decode symbols only** (`Etch.kt`) | **IDL-only gap** |
| `sas_logout` | **Yes** — desk state machine “selten” | Docs optional; **no code caller** in AAIdrive/idrivelab `.kt` | **IDL-only gap** |

None of the three appear in B3 FIELD_B3 raw SAS_VERIFY narrative or Dec 2026 F20 jsonl method harvest — not merely omitted from happy-path write-ups.

Experiments: [SAS-EXPERIMENTS.md](SAS-EXPERIMENTS.md).