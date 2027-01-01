# A-2026-191 — BMW RHMI iDrive Basic ID5 post-READY (F20, Dec 2026)

> **Konsolidiert in [A-2026-207](../bmw-rhmi-complete-2027-01/README.md).** Rohbefunde und [CONTRADICTIONS.md](CONTRADICTIONS.md) bleiben hier; domänenweite Kreuzprüfung siehe [RHMI-CONTRADICTIONS.md](../bmw-rhmi-complete-2027-01/RHMI-CONTRADICTIONS.md).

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
  - bmw-rhmi-connected-analysis-desk-2026-12
  - bmw-rhmi-resource-package-differential-2026-12
  - bmw-rhmi-music-handle23-field-2026-11-21
  - bmw-rhmi-imagedata-wire-2026-12
  - f20-idfrivelab-post-sas-cds-2026-12
note: >
  Cross-repo synthesis after A-2026-190 closed the upload/initialize barrier.
  Campaign pin e0d1461 (0.2.21 desk) plus field Nachzug idrivelab be75373 (Basic 0.3.12).
  Field exports cited by path only — not vendored. transfer_limits: bmw_host_specific.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).  
Widersprüche: [CONTRADICTIONS.md](CONTRADICTIONS.md).

---

## 1. Executive Summary

Nach erfolgreichem **ID5-Ressourcenpfad** und **`rhmi_initialize`** (A-2026-190: Upload ≠ READY) ist am F20 der **READY**-Zustand unter **`id5-spotify-basic-rhmi`** mit **`lab.idrive.basic.rhmi`** belegt (#33/#34). Die verbleibende Handler-Barriere aus #27–#29 ist für das akzeptierte Profil **teilweise SUPERSEDED**: explizites **`actionId=-1`** auf `rhmi_addActionEventHandler` schließt die Kante (#31 vs #33, `C-ID5-POST-001`).

**Post-READY** trennt dieses Audit **FIELD** (Toolbar-Wire, Operator, Shell-`setData`) von **CODE/DESK** (Menü-Lab 0.2.18–0.2.21 @ Pin e0d1461) und von **DEBUG** (Wire-RPC-ACKs ≠ Produkt-ACK, ≠ normatives E22-#39).

**28.12.2026 (Nachmittag):** Basic **0.3.12** / vc **88**, Profil **`id5-spotify-basic-rhmi`**, Fokus **`audioHmiState` 24** — dynamische Toolbar-**IMAGEID** auf **465–475** (inkl. **1000** auf **465**) operator-sichtbar; Tooltips **464–474**; Host-Listen **515/554/530/570**; **616@23** nur Draht, HU-Sicht **REJECTED** (scoped). `C-ID5-POST-007` bleibt historisch für e0d1461; **`C-ID5-POST-S02`** für 0.3.12-Feld.

| Lauf | Build | Kurz |
|------|-------|------|
| **#33** | 0.2.11 | READY, Musik-AM, `actionId=-1`, VIEW offen |
| **#34** | 0.2.12 | READY, `lab.idrive.basic.rhmi`, View + `CONTROLS_WORK=true` |
| **#38** | 0.2.15 | Toolbar 238–243 / 198–213, `CONTROLS_WORK=true`, kein ACK |
| **#41** | 0.2.16.1 | `id5-basic-lab` + `NORMAL` → `reference_unavailable` |
| **#42** | 0.2.16.1 | Shell-`setData`, Debug-ACK nur 238/198, `CONTROLS_WORK=false` |
| **RS-28-001** | 0.3.12 | P0 **616/154@23** Draht; State-24 Executor + Menü-Lab Feld |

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
| technology-audit | `main` | `bfe0c78…` (HEAD beim Nachzug) | Audit-SoT |
| idrivelab (Desk-Kampagne) | `main` | `e0d1461` | Basic **0.2.21.0** / vc **73** — `C-ID5-POST-007` historisch |
| idrivelab (Feld 28.12.) | `main` | **`be75373`** | Basic **0.3.12** / vc **88**, State-24-Bericht, XML |
| AAIdrive (Listen-Referenz) | `main` | **`cc81d8e`** | 3-Zellen-Liste / IMAGEDATA — kein Basic-Feld |
| Inbox (Host) | — | — | `~/idrive-lab/inbox/basic-menu/` · `basic-debug-probes/` |

Normativ @ be75373: `docs/lab-results/lab-results-20261228-f20-basic-state24-menu-lab-field.md`, `ui_description.xml`, Executor-Examples `state24-*.json`.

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
| 8 | State-24 Menü-Lab (Icons/Texte/Listen) F20 unter 0.3.12 | **teil-erfüllt** (28.12.; Listenwahl ohne Dist **offen**) |

---

## 5. Bezug A-2026-190 (nur Referenz)

| A-190 Claim | Status in A-191 |
|-------------|-----------------|
| **`C-RPKG-014`** (#27–#29 `HU_EXCEPTION` nach `initialize`) | **historischer FACT** unverändert |
| **`C-RPKG-015`** (Handler-Ursache UNKNOWN) | **teil-SUPERSEDED** für fehlendes `actionId` (#31 vs #33); Rest **UNKNOWN** (`C-ID5-POST-S01`) |
| **`C-RPKG-R03`** (Spotify-SAS ⇒ READY) | **REJECTED** weiterhin; #34 READY ändert das nicht (`C-ID5-POST-R02`) |

A-190 wird **nicht** umgeschrieben.

---

## 6. Nächste Messung (F20-Plan, zur Prüfung — kein Ergebnis)

1. **`~/idrive-lab/dist/iDriveBasic-debug.apk`** installieren (Dist nach 28.12. ~16:30, gleicher vc **88**, neuer Bytecode mit Listenwahl).
2. Profil **`id5-spotify-basic-rhmi`**, **`audioHmiState` 24**, Executor `state24-list-descriptions` oder `rhmi_set_phone_menu` (nach HU-Reset erneut anmelden).
3. **Apps** (Toolbar → Liste **515**): erste Zeile wählen — Titel **447** / Artist **445** **ohne** Host-`rhmi_shell_apply`.
4. Danach erst **PiDrive:** Profil **`id5-pidrive-basic-rhmi`**, Mission **`RHMI-PIDRIVE-STATE24-001`**.
5. Weiter offen unverändert: **`id5-basic-lab` READY @ `launch=F20`** (`C-ID5-POST-008`); normatives **E22-#39** (`C-ID5-POST-009`).

---

## 7. Knowledge Feedback

- **Application:** [`projects/idrivelab/applications/bmw-rhmi.md`](../../projects/idrivelab/applications/bmw-rhmi.md) — Pin **`be75373`**, Ebene-C inkl. 28.12.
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
| **State 24 Feld** | `docs/lab-results/lab-results-20261228-f20-basic-state24-menu-lab-field.md` @ **be75373** |
| XML States | `app-basic/src/main/assets/rhmi/id5/ui_description.xml` |

Kanonischer Inbox-Pin #42:  
`~/idrive-lab/inbox/basic-menu/run-1798284689674-42-cc8a4f65-191e-42cc-9915-a6d1a93debb1.json`