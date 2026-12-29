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

Pins: iDriveLab `main` **`be75373`** (iDrive Basic **0.3.12** / `versionCode` **88**, Feld 28.12.2026).  
Desk-Historie Menü-Lab 0.2.18–0.2.21: **`e0d1461`** (vc **73**, Claim `C-ID5-POST-007`).  
Vorgänger-Pin A-2026-190: `9b62b71` (0.2.10).  
Normativ im Ursprungsrepo: `docs/basic/RHMI-PROTOCOL-REFERENCES.md`, `docs/basic/RHMI-LIST-MECHANICS.md`, `docs/basic/E22-ACTION-RESEARCH.md`, `docs/basic/ID5-DESCRIPTION-MAP.md`, `tools/rhmi-digest-matrix.py`.  
Desk-Audits: [A-2026-194](../../../audits/bmw-rhmi-connected-analysis-desk-2026-12/) (Protokollsemantik), [A-2026-195](../../../audits/bmw-rhmi-id5-events-entic-desk-2026-12/) (ID5 Events/IC). Digest: `docs/basic/RHMI-FIELD-PRIORITIES.md`.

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
| Menü-Lab 0.2.18–0.2.21 ohne F20 ≥0.2.17 @ e0d1461 | `C-ID5-POST-007` | CODE/DESK (historisch) |
| Inbox #42 ↔ Bericht konsistent | `C-ID5-POST-010` | FIELD |
| State-24 Toolbar IMAGEID 465–475 sichtbar (0.3.12) | `C-ID5-POST-011` | FIELD |
| Tooltips 464–474 / Host-Shell 447/445 | `C-ID5-POST-012` / `013` | FIELD + DEBUG |
| Listen-Text Host 515/554/530/570 | `C-ID5-POST-014` | FIELD |
| Spaltenköpfe 513/514 nur Draht | `C-ID5-POST-015` | FIELD (wire) |
| 616@23 HU-Sichtbarkeit | `C-ID5-POST-016` | REJECTED (scoped) |
| Listenwahl auf Lauf-APK | `C-ID5-POST-017` | UNKNOWN |
| Listenwahl-Handler im Repo | `C-ID5-POST-018` | CODE/DESK |
| State-23 Toolbar Properties 616–621 | `C-ID5-POST-019` / `020` | DESK / INFERENCE |
| PiDrive-Profil F20 | `C-ID5-POST-024` | UNKNOWN |
| Listen-Zelle IMAGEDATA | `C-ID5-POST-026` | UNKNOWN |

**SUPERSEDED (teil):** `C-RPKG-015` → `C-ID5-POST-S01`; Menü-Lab-F20-Lücke @ 0.3.12 → `C-ID5-POST-S02` (neben historischem `C-ID5-POST-007`).  
**REJECTED:** Upload/`initialize` = READY; DEBUG-ACK = Produkt; State-23-Toolbar-Sicht über 616–621 (`C-ID5-POST-R05`); Inbox-Replay JA für 616/List (`C-ID5-POST-R04`/`R06`).

## Offene Fragen

- **E22-#39:** ein normatives ACK `confirmId=1` + Operator-HU (`C-ID5-POST-009`).
- **`id5-basic-lab` READY** unter `launch=F20` @ 0.2.21 (`C-ID5-POST-008`).
- **Listenwahl ohne Host** mit Dist-APK (`C-ID5-POST-017`); **PiDrive** F20 (`C-ID5-POST-024`); **State-23-Inhalt** 615/622/624–626 (`C-ID5-POST-021`); **FM-Detour-Ursache** (`C-ID5-POST-023`).

## Verwandt

- Technology: [`bmw-rhmi`](../../../technologies/bmw-rhmi/SHEET.md)
- Audit (aktiv): [A-2026-191](../../../audits/bmw-rhmi-id5-post-ready-f20-2026-12/README.md)
- Audit (geschlossen): [A-2026-190](../../../audits/bmw-rhmi-resource-package-differential-2026-12/README.md)