# Scope — A-2026-196

## In scope

- Full local inventory of **BMWConnectedAnalysis** `docs/` and `aidl/` at pinned commit.
- **Command inventory** for Etch methods/callbacks from **IDriveConnectKit** `BMWRemoting.etch` (SOURCE-CODE-FACT), cross-linked to BCA mentions where present.
- Catalogues for **events**, **action types**, **model types**, **property IDs** from BCA tables.
- **Known Apps** and basecore DESCRIPTION digests from `known-apps.md`.
- Correlation with existing **technology-audit** campaigns **A-2026-186** through **A-2026-195** (and **A-2026-188**, **A-2026-190** where RHMI/CDS).
- **F20 evidence matrix** strictly from prior **MEASURED** / **WIRE** claims — no upgrade from documentation.
- Machine-readable **`command-inventory.yaml`** for Research Engine / capability proposals.

## Out of scope

- PKCS#7, challenges, VIN, or inbox raw bytes in git.
- Executing field missions or changing iDrive Basic product code.
- Declaring streaming/fullscreen **MEASURED** without dedicated FS-* missions.
- Treating PiDrive or simulator behaviour as F20 proof.
- Deep re-audit of closed SAS/crypto campaigns unless new inbox contradicts.

## Supersedes / complements

- **A-2026-194** — narrow RHMI protocol semantics (subset of this inventory).
- **A-2026-195** — ID5 DESCRIPTION events + EntIC desk synthesis.
- This audit **does not close** open F20 transfer items from 194/195; it **indexes** them and proposes missions.