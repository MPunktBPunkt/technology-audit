# Etch service matrix

| Service | Category | Kit | BCA | AAIdrive | Addons | iDriveLab | F20 | Status | Detail audit |
|---------|----------|:---:|:---:|:---:|:---:|:---:|:---:|:---:|-------------|
| AM | APPLICATION_MANAGEMENT | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | F20-MEASURED | A-2026-201 |
| AV | MEDIA_AUDIO | ✓ | ✓ | ✓ | ✗ | ✓ | ✓ | F20-MEASURED | — |
| CDS | VEHICLE_DATA | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | F20-MEASURED | A-2026-200 |
| INFO | SYSTEM | ✓ | ✗ | ✗ | ✗ | decode† | ✗ | F20-NOT-CAPTURED | A-2026-204 |
| MAP | NAVIGATION | ✓ | ✓ | ✗ | ✗ | ✗ | ✗ | F20-NOT-CAPTURED | A-2026-205 |
| RHMI | HMI | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | F20-MEASURED | A-2026-207 |
| SAS | SECURITY | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | F20-MEASURED | A-2026-186 |
| VER | SYSTEM | ✓ | ✗ | ✓ | ✗ | ✓ | ✓ | F20-MEASURED | A-2026-206 |

**Totals:** 8 logical services on single `BMWRemoting` Etch interface.

† INFO: iDriveLab `Etch.kt` decoder symbols only — not an application caller ([A-2026-204](../bmw-info-complete-2027-01/README.md)).
