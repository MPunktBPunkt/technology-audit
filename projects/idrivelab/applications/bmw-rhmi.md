# Project Application: bmw-rhmi in iDriveLab

```yaml
project_id: idrivelab
tech_slug: bmw-rhmi
status: active
sheet: ../../../technologies/bmw-rhmi/SHEET.md
audit: ../../../audits/bmw-rhmi-resource-package-differential-2026-12/
maturity:
  technology: R2
  implementation: R2
  field_evidence: R3
  reusability: W2
```

Pins: iDriveLab `main` `9b62b71` (iDrive Basic **0.2.10** / `versionCode` 60).  
Normativ im Ursprungsrepo: `docs/basic/RHMI-EVIDENCE.md`, `docs/basic/DEVELOPER-MENU-RHMI.md`, `tools/rhmi-digest-matrix.py`.

## Rolle (Ebene B)

- **iDrive Basic** (`lab.idrive.basic`): Debug-HU-Menü mit RHMI-Profilen (`BasicRhmiCatalog`), SAS-Profil-Sync (`SasProfileSync`), Feldjournal/Export (`FieldJournal`).
- **iDriveLab** (`lab.idrive.console`): CDS/RHMI-Lab-App — SAS/CDS-Audits unter A-2026-189, nicht mit Resource-Differential vermischen.

ID5-Referenzbytes: `app-basic/src/main/assets/rhmi/id5/` (gleiche Größen/MD5 wie AAIdrive Spotify/bmw-Triplet).

## Ebene C — F20 (Dez 2026)

| Claim | Claim-ID | Evidence-ID | Status |
|-------|----------|-------------|--------|
| `basic-minimal` DESCRIPTION miss → `setResource failed` | `C-RPKG-005` / `006` | `EVID-F20-22-BASIC-024` | `FACT` |
| ID5 + Smartthings SAS → reject (#25) | `C-RPKG-011` | `EVID-F20-24-BASIC-ID5-25` | `FACT` |
| ID5 + Spotify SAS → upload OK×3, `initialize` OK (#27) | `C-RPKG-010` | `EVID-F20-24-BASIC-ID5-27` | `FACT` |
| Gleiches Profil #26 scheitert (Repro offen) | `C-RPKG-012` | `EVID-F20-24-BASIC-ID5-26` | `FACT` |
| `addActionEventHandler` → `HU_EXCEPTION` nach `initialize` | `C-RPKG-014` | `EVID-F20-24-BASIC-ID5-27` … `29` | `FACT` |
| Handler-Reject-Ursache | `C-RPKG-015` | — | `UNKNOWN` |
| Desk: ID5 SHA ∈ Spotify APP leaf, ∉ Smartthings | `C-RPKG-009` | `EVID-DESK-RHMI-DIGEST-MATRIX` | `FACT` |

**REJECTED:** `checkResource` CACHED nach #28/#29 als Upload-Autorisierung (`C-RPKG-R04`). Spotify-SAS allein = READY (`C-RPKG-R03`).

## Offene Fragen

- F20 **0.2.10:** `id5-spotify-basic-rhmi` vs `id5-spotify-music-am` — nur `addHmiEventHandler` / `addActionEventHandler`; Exportfelder `amAppId`, `amEventIdent`, `rhmiEventIdent`.
- Repro gold path #27 vs #26.

## Verwandt

- Technology: [`bmw-rhmi`](../../../technologies/bmw-rhmi/SHEET.md)
- Audit: [A-2026-190](../../../audits/bmw-rhmi-resource-package-differential-2026-12/README.md)