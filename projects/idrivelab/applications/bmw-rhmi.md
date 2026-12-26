# Project Application: bmw-rhmi in iDriveLab

```yaml
project_id: idrivelab
tech_slug: bmw-rhmi
status: active
sheet: ../../../technologies/bmw-rhmi/SHEET.md
audit: ../../../audits/bmw-rhmi-id5-post-ready-f20-2026-12/
maturity:
  technology: R2
  implementation: R2
  field_evidence: R3
  reusability: W2
```

Pins: iDriveLab `main` **`e0d1461`** (iDrive Basic **0.2.21.0** / `versionCode` **73**).  
Vorgänger-Pin A-2026-190: `9b62b71` (0.2.10).  
Normativ im Ursprungsrepo: `docs/basic/RHMI-EVIDENCE.md`, `docs/basic/E22-ACTION-RESEARCH.md`, `docs/basic/ID5-DESCRIPTION-MAP.md`, `tools/rhmi-digest-matrix.py`.

## Rolle (Ebene B)

- **iDrive Basic** (`lab.idrive.basic`): Debug-HU-Menü mit RHMI-Profilen (`BasicRhmiCatalog`), SAS-Profil-Sync (`SasProfileSync`), Feldjournal/Export (`FieldJournal`).
- **iDriveLab** (`lab.idrive.console`): CDS/RHMI-Lab-App — SAS/CDS-Audits unter A-2026-189, nicht mit Resource-Differential vermischen.

ID5-Referenzbytes: `app-basic/src/main/assets/rhmi/id5/` (gleiche Größen/MD5 wie AAIdrive Spotify/bmw-Triplet).

## Ebene C — F20 (Dez 2026)

### Geschlossen (A-2026-190, Ressourcenpfad)

| Claim | Claim-ID | Status |
|-------|----------|--------|
| `basic-minimal` DESCRIPTION miss → `setResource failed` | `C-RPKG-005` / `006` | `FACT` |
| ID5 + Spotify SAS → upload OK×3, `initialize` OK (#27) | `C-RPKG-010` | `FACT` |
| `addActionEventHandler` → `HU_EXCEPTION` (#27–#29, historisch) | `C-RPKG-014` | `FACT` |
| Desk: ID5 SHA ∈ Spotify APP leaf | `C-RPKG-009` | `FACT` |

### Post-READY (A-2026-191, aktiv)

| Claim | Claim-ID | Stufe |
|-------|----------|-------|
| `actionId=-1` auf Handler (#31 vs #33) | `C-ID5-POST-001` | FIELD |
| READY + View unter `lab.idrive.basic.rhmi` (#34) | `C-ID5-POST-002` | FIELD |
| E22 Toolbar-Paare 238–243 / 198–213 (#38) | `C-ID5-POST-003` | FIELD |
| #42 Shell-`setData`, Debug-ACK nur 238/198 | `C-ID5-POST-004` | FIELD+DEBUG |
| `id5-basic-lab` + `NORMAL` → `reference_unavailable` (#41) | `C-ID5-POST-005` | FIELD |
| Menü-Lab 0.2.18–0.2.21 ohne F20 ≥0.2.17 | `C-ID5-POST-007` | CODE/DESK |
| Inbox #42 ↔ Bericht konsistent | `C-ID5-POST-010` | FIELD |

**SUPERSEDED (teil):** `C-RPKG-015` fehlendes `actionId` → `C-ID5-POST-S01`.  
**REJECTED:** Upload/`initialize` = READY (`C-RPKG-R03`, `C-ID5-POST-R02`); DEBUG-ACK = Produkt (`C-ID5-POST-R01`).

## Offene Fragen

- **E22-#39:** ein normatives ACK `confirmId=1` + Operator-HU (`C-ID5-POST-009`).
- **`id5-basic-lab` READY** unter `launch=F20` @ 0.2.21 (`C-ID5-POST-008`).

## Verwandt

- Technology: [`bmw-rhmi`](../../../technologies/bmw-rhmi/SHEET.md)
- Audit (aktiv): [A-2026-191](../../../audits/bmw-rhmi-id5-post-ready-f20-2026-12/README.md)
- Audit (geschlossen): [A-2026-190](../../../audits/bmw-rhmi-resource-package-differential-2026-12/README.md)