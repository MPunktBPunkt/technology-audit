# A-2026-191 — BMW RHMI iDrive Basic ID5 post-READY (F20, Dec 2026)

```yaml
id: bmw-rhmi-id5-post-ready-f20-2026-12
audit_id: A-2026-191
title: iDrive Basic ID5 behaviour after rhmi_initialize / READY on F20
project_id: idrivelab
profile: ops-field
started: 2026-12-24
ended: null
status: active
environment: mixed
standard_version: "0.7.2"
technologies:
  - bmw-rhmi
  - bmw-etch-rpc
  - bmw-sas-auth
related_audits:
  - bmw-rhmi-resource-package-differential-2026-12
  - bmw-rhmi-music-handle23-field-2026-11-21
  - bmw-rhmi-imagedata-wire-2026-12
  - f20-idfrivelab-post-sas-cds-2026-12
note: >
  Cross-repo synthesis after A-2026-190 closed the upload/initialize barrier.
  iDriveLab pin e0d1461 (Basic 0.2.21.0). Field exports cited by path only —
  not vendored. transfer_limits: bmw_host_specific.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).  
Widersprüche: [CONTRADICTIONS.md](CONTRADICTIONS.md).

---

## 1. Executive Summary

Nach erfolgreichem **ID5-Ressourcenpfad** und **`rhmi_initialize`** (A-2026-190: Upload ≠ READY) ist am F20 der **READY**-Zustand unter **`id5-spotify-basic-rhmi`** mit **`lab.idrive.basic.rhmi`** belegt (#33/#34). Die verbleibende Handler-Barriere aus #27–#29 ist für das akzeptierte Profil **teilweise SUPERSEDED**: explizites **`actionId=-1`** auf `rhmi_addActionEventHandler` schließt die Kante (#31 vs #33, `C-ID5-POST-001`).

**Post-READY** trennt dieses Audit **FIELD** (Toolbar-Wire, Operator, Shell-`setData`) von **CODE/DESK** (Menü-Lab 0.2.18–0.2.21 ohne F20-Export ≥0.2.17) und von **DEBUG** (Wire-RPC-ACKs ≠ Produkt-ACK, ≠ normatives E22-#39).

| Lauf | Build | Kurz |
|------|-------|------|
| **#33** | 0.2.11 | READY, Musik-AM, `actionId=-1`, VIEW offen |
| **#34** | 0.2.12 | READY, `lab.idrive.basic.rhmi`, View + `CONTROLS_WORK=true` |
| **#38** | 0.2.15 | Toolbar 238–243 / 198–213, `CONTROLS_WORK=true`, kein ACK |
| **#41** | 0.2.16.1 | `id5-basic-lab` + `NORMAL` → `reference_unavailable` |
| **#42** | 0.2.16.1 | Shell-`setData`, Debug-ACK nur 238/198, `CONTROLS_WORK=false` |

---

## 2. Forschungsfrage und Scope

**Frage:** Nach READY auf der akzeptierten **ID5-Shell** (`id5-spotify-basic-rhmi`): Was ist **FIELD**, was **DEBUG/DESK/CODE**, und was aus **A-2026-190** bleibt **historisch** / **SUPERSEDED** / **UNKNOWN**?

**Im Scope:** Handler/`actionId=-1`, Focus/State 24, Shell-`setData`, Toolbar, ACK/`confirmId` (getrennt), Listen/Tooltips (Menü-Lab), **IMAGEID** vs **IMAGEDATA**, Profile **`id5-spotify-basic-rhmi`** vs **`id5-basic-lab`**.

**Nicht im Scope:** SAS-Login neu messen, CDS, eigene DESCRIPTION/Upload-Whitelist, iDriveLab-Console-RHMI, Screen-Mirror-Implementierung. **`id5-mirror-lab`** ist kein ausgeliefertes Profil.

**Transfer limits:** BMW F20 NBT Evo lab car; OnePlus CPH2581; myBMW tunnel; `bmw_host_specific`.

---

## 3. Untersuchte Repositories und Datenstände

| Repo | Branch | Commit | Rolle |
| --- | --- | --- | --- |
| technology-audit | `audit/a-2026-191-id5-post-ready-f20` | (this PR) | Audit-SoT |
| idrivelab | `main` | `e0d1461` | Basic **0.2.21.0** / vc **73**, Lab-Berichte, Assets |
| Inbox (Host) | — | — | `~/idrive-lab/inbox/basic-menu/` — Roh-JSON nicht in git |

Normativ im Ursprungsrepo @ Pin: `docs/basic/RHMI-EVIDENCE.md`, `E22-ACTION-RESEARCH.md`, `ID5-DESCRIPTION-MAP.md`, `CHANGELOG.md`.

---

## 4. Exit-Kriterien

| # | Kriterium | Status |
|---|-----------|--------|
| 1 | READY unter `id5-spotify-basic-rhmi` + Basic-RHMI-Identität dokumentiert (#34) | **erfüllt** |
| 2 | `actionId=-1`-Handler-Fakt vs A-190 #27–#29 SUPERSEDED-Teil abgegrenzt | **erfüllt** |
| 3 | E22 Toolbar-Einzeldruck (#38) und E22-Feldsession (#42) getrennt von Menü-Lab CODE | **erfüllt** |
| 4 | `id5-basic-lab` Startmodus (`NORMAL` vs `F20`) dokumentiert | **erfüllt** |
| 5 | Normatives **E22-#39** (ein Produkt-ACK `confirmId=1`, Operator-HU) | **offen** |
| 6 | **BASIC_LAB** READY @ 0.2.21 am F20 (`launch=F20`) | **offen** |
| 7 | Inbox-Rohprüfung kanonisch #42 vs Bericht (Exit 6 Audit-Assist) | **erfüllt** (26.12. Assistenz-Lauf) |

---

## 5. Bezug A-2026-190 (nur Referenz)

| A-190 Claim | Status in A-191 |
|-------------|-----------------|
| **`C-RPKG-014`** (#27–#29 `HU_EXCEPTION` nach `initialize`) | **historischer FACT** unverändert |
| **`C-RPKG-015`** (Handler-Ursache UNKNOWN) | **teil-SUPERSEDED** für fehlendes `actionId` (#31 vs #33); Rest **UNKNOWN** (`C-ID5-POST-S01`) |
| **`C-RPKG-R03`** (Spotify-SAS ⇒ READY) | **REJECTED** weiterhin; #34 READY ändert das nicht (`C-ID5-POST-R02`) |

A-190 wird **nicht** umgeschrieben.

---

## 6. Nächste Messung (aus README, unverändert)

1. **A:** Basic **0.2.21.0**, Profil **`id5-basic-lab`**, Menü **`launch=F20`** bis READY (nach `RhmiReferencePolicy` 0.2.17).
2. **B:** **0.2.21.0**, **`id5-spotify-basic-rhmi`**, normatives **E22-#39**: ein Toolbar-ACK mit **`confirmId=1`**, getrennte Provenance vom Debug-Kanal.

---

## 7. Knowledge Feedback

- **Application:** [`projects/idrivelab/applications/bmw-rhmi.md`](../../projects/idrivelab/applications/bmw-rhmi.md) — Pin `e0d1461`, Ebene-C-Tabelle post-READY.
- **Technology (Ebene A):** [`technologies/bmw-rhmi/SHEET.md`](../../technologies/bmw-rhmi/SHEET.md) — Lifecycle-Hinweis `actionId=-1` / READY≠initialize (ohne F20-Laufnummern).

---

## 8. Ergebnislinks (iDriveLab @ `e0d1461`, lesen only)

| Thema | Bericht |
|-------|---------|
| READY #33 | `docs/lab-results/lab-results-20261224-f20-basic-0211-run33-ready.md` |
| READY #34 | `docs/lab-results/lab-results-20261224-f20-basic-0212-run34-ready.md` |
| E22 #38 | `docs/lab-results/lab-results-20261225-f20-basic-0215-run38-e22-toolbar.md` |
| #40–#42 | `docs/lab-results/lab-results-20261226-f20-basic-0216-field.md` |
| Menü-Lab | `docs/lab-results/lab-results-20261226-idf5-menu-lab-gesamtbericht.md` |
| XML States | `app-basic/src/main/assets/rhmi/id5/ui_description.xml` |

Kanonischer Inbox-Pin #42:  
`~/idrive-lab/inbox/basic-menu/run-1798284689674-42-cc8a4f65-191e-42cc-9915-a6d1a93debb1.json`