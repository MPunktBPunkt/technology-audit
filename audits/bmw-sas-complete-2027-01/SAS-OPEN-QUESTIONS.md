# SAS open questions (prioritized)

## P0 — session lifecycle for iDriveLab

| ID | Question |
|----|----------|
| OQ-SAS-001 | Should iDriveLab emit **`sas_logout`** on graceful disconnect (today: decode only)? |
| OQ-SAS-002 | Does HU invalidate Etch session without logout when TCP drops (A/B vs explicit logout)? |

## P1 — permission / CRL semantics

| ID | Question |
|----|----------|
| OQ-SAS-003 | What `byte[]` payload does **`sas_permission`** expect, and what does returned `string` encode? |
| OQ-SAS-004 | Is **`sas_crl`** used for revocations in production apps, or legacy IDL? |

## P2 — corpus

| ID | Question |
|----|----------|
| OQ-SAS-005 | Single-session sufficiency vs B3 multi-channel parallel logins (observed, not proven minimal) |
| OQ-SAS-006 | Gate B2 standalone credential acceptance (field-crypto OPEN — out of product path) |