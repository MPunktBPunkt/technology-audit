# A-2026-190 — BMW RHMI Resource Package Differential (Dec 2026)

> **Konsolidiert in [A-2026-207](../bmw-rhmi-complete-2027-01/README.md).** Rohbefunde, [CONTRADICTIONS.md](CONTRADICTIONS.md) und [DIFFERENTIAL-MATRIX.md](DIFFERENTIAL-MATRIX.md) bleiben hier.

```yaml
id: bmw-rhmi-resource-package-differential-2026-12
audit_id: A-2026-190
title: AAIdrive reference RHMI package vs iDrive Basic DESCRIPTION on F20
project_id: idrivelab
profile: ops-field
started: 2026-12-22
ended: 2026-12-24
status: closed
environment: mixed
standard_version: "0.7.2"
technologies:
  - bmw-rhmi
  - bmw-etch-rpc
  - bmw-sas-auth
related_audits:
  - bmw-rhmi-music-handle23-field-2026-11-21
  - bimmergestalt-rhmi-checkresource-2026-11-17
  - nbt-evo-bt-control-plane-closure-2026-11-21
  - bmw-rhmi-imagedata-wire-2026-12
  - f20-idfrivelab-post-sas-cds-2026-12
  - mybmw-tunnel-sas-transport-2026-12
note: >
  Cross-repo synthesis. Dec 24 supplement: iDrive Basic F20 runs #25–#29 via
  iDriveLab reports + host inbox JSON (not vendored). No OEM resource blobs in git.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).  
Supplements: [RESOURCE-INVENTORY.md](RESOURCE-INVENTORY.md) · [SOURCE-WIRE-CORRELATION.md](SOURCE-WIRE-CORRELATION.md) · [DIFFERENTIAL-MATRIX.md](DIFFERENTIAL-MATRIX.md) · [CONTRADICTIONS.md](CONTRADICTIONS.md).

---

## 1. Executive Summary

Am F20 funktioniert der **AAIdrive-Musikpfad** mit einem **dreierteiligen Ressourcenpaket** (DESCRIPTION + TEXTDB + IMAGEDB) aus dem **Spotify-Layout** (92 085 B, MD5 `e9e31c31…`). In B3 war alles bereits im HU-Cache (**11× `checkResource` gesamt**, davon **3×** auf Music-Handle 23); im Dezember bestätigen instrumentierte AAIdrive-Lab-Journale dieselben Größen/Fingerabdrücke ohne `setResource`-Fehler.

**iDrive Basic** (`basic-minimal`, 933 B DESCRIPTION) und **iDriveLab**-Minimal-XML scheitern am F20 **frühest** an der **ersten** `setResource(DESCRIPTION)` nach **`checkResource` miss** — **bevor** TEXTDB/IMAGEDB überhaupt vorkommen. **Neu (24.12.):** Mit **Spotify APP-Leaf** + gebündeltem **ID5-Triplet** kann Basic dieselben Bytes **hochladen** (`#27`, `C-RPKG-010`); **Smartthings-SAS + ID5** bleibt **reject** (`#25`). **Upload ≠ READY:** nach `initialize` scheitert `rhmi_addActionEventHandler` mit **HU_EXCEPTION** (`#27–#29`, `C-RPKG-014`). Desk-Digest-Listen sind mit repariertem **rhmi-digest-matrix** lesbar (`C-RPKG-009`); Whitelist-Korrelation **INFERENCE** (`C-RPKG-H01`).

---

## 2. Forschungsfrage und Scope

**Frage:** Welche beobachtbaren Unterschiede bestehen zwischen der funktionierenden AAIdrive-Music-Ressource und der abgelehnten Basic-DESCRIPTION — getrennt nach Identifikation, lokaler Datei, Clientnutzung, HU-Cache, Installation, Freigabe, Initialisierung und Laufzeit?

**Im Scope:** Evidenzinventur, Ressourcenpakete, XML-Strukturvergleich (Desk), Source-Wire-Korrelation, SAS/Digest-Werkzeuggrenzen, Widersprüche, Wissenslücken A+B.

**Nicht im Scope:** Neue Feld-/BT-Sessions, PKCS#7-Exfiltration, Änderungen an AAIdrive/Basic/idrivelab/idrivesim.

**Transfer limits:** BMW F20 NBT Evo lab car; myBMW tunnel; `bmw_host_specific` — nicht auf beliebige HUs verallgemeinern.

---

## 3. Untersuchte Repositories und Datenstände

| Repo | Pfad | Branch | Commit | Dirty | Rolle |
| --- | --- | --- | --- | --- | --- |
| technology-audit | `/home/martin/projects/technology-audit` | main | `741e26df` | clean | Audit-SoT |
| idrivelab | `…/idrivelab` | main | `9b62b71` | clean | Basic 0.2.10, W0, Feldberichte 24.12. |
| idrivesim | `…/idrivesim` | main | `f564e110` | `.cache/` | B3 fixtures, sim |
| AAIdrive | `…/AAIdrive` | main | `18a19de` | ahead 3 | Referenz-Assets |
| IDriveConnectKit | `…/IDriveConnectKit` | main | `95492b0` | clean | IDL / RHMI |
| bt-analyzer | `…/bt-analyzer` | main | `21a5da41` | deleted docs logs | B3 Primär |
| Inbox | `~/idrive-lab/inbox/` | — | — | — | Dez-Lab, Basic-Verify |
| Dist | `~/idrive-lab/dist/` | — | — | — | APKs, p7b |

Historische Pins (Briefing): AAIdrive `246e11d4` / `18a19de`; Kit `95492b0`. B3-Messung = GateB `2026-11-21` unabhängig vom heutigen AAIdrive-HEAD.

---

## 4. Wichtigste neue Erkenntnisse

1. **Music-Paket desk + Feld geschlossen** für Spotify/bmw-Triplet (C-RPKG-002).
2. **B3 `11× checkResource`** aufgeschlüsselt: **5× DESCRIPTION, 2× TEXTDB, 4× IMAGEDB** über Handles 21–25 (C-RPKG-003).
3. **Dezember-AAIdrive** exportiert `resources-index.jsonl` mit TEXTDB/IMAGEDB-Größen — schließt November-Lücke „Bytes fehlen“ (nicht „Digest-Liste“).
4. **Basic** scheitert an DESCRIPTION-Upload; fehlende IMAGEDB/TEXTDB sind **keine** unmittelbare Ursache (C-RPKG-008).
5. **SUPERSEDED:** „Music DESCRIPTION blob fehlt im Repo“ (A-2026-120) — Assets liegen unter `carapplications/spotify/`.
6. **ID5 + Spotify-SAS:** Feld-Upload aller drei Typen unter `lab.idrive.basic.rhmi` (`#27`, C-RPKG-010); Repro offen (`#26`, C-RPKG-012).
7. **Digest-Paarung desk + Feld:** APP-Leaf Listen lesbar; Smartthings NO_MATCH / Spotify MATCH (`C-RPKG-009`, `C-RPKG-H01`).
8. **Post-initialize:** Action-Handler **HU_EXCEPTION**; Ursache **UNKNOWN** (`C-RPKG-015`).

---

## 5. Bereits geschlossene Fragen (durch diesen Lauf)

| Frage | Status |
| --- | --- |
| Welches AAIdrive-Layout nutzte B3 Music? | Spotify 92 085 B (**CLOSED**) |
| Sind TEXTDB/IMAGEDB-Größen für Referenzpfad bekannt? | Ja, 393 / 162483 B BMW zips (**CLOSED**) |
| Gehören alle 11 B3 checks zu Music? | **Nein** — 3 zu H23 (**CLOSED**) |
| Stoppt Basic vor anderen Resource-Typen? | Ja (**CLOSED**) |
| Hilft Simulator für Basic-Layout? | rhmi/ready auf 7T (**CLOSED**, sim only) |

---

## 6. Ressourceninventur (Kurz)

Siehe [RESOURCE-INVENTORY.md](RESOURCE-INVENTORY.md).

| Pfad | Desk vollständig | F20 autorisiert |
| --- | --- | --- |
| Music spotify/bmw | 3/3 | cache 3/3 (B3 + Dec) |
| Basic minimal | 1/1 | 0/1 |
| iDriveLab minimal | 1/1 | 0/1 |

---

## 7. Evidence Graph

```mermaid
flowchart TB
  subgraph field_nov [FIELD Nov B3]
    B3[B3 GateB capture]
    H23[Handle 23 Music]
    B3 --> H23
  end
  subgraph desk [DESK]
    AA[AAIdrive carapplications]
    BAS[Basic DESCRIPTION 933B]
  end
  subgraph field_dec [FIELD Dec]
    JL[AAIdrive remoting journal]
    BF[Basic 0.2.4 F20]
  end
  AA -->|MD5 match| H23
  JL -->|sizes match| AA
  BAS -->|check miss| BF
  BF -->|setResource failed| X[No initialize]
  H23 -->|cache hit| OK[initialize + setData]
```

---

## 8. Differentialmatrix

Vollständig: [DIFFERENTIAL-MATRIX.md](DIFFERENTIAL-MATRIX.md).

---

## 9. Widersprüche und Negativwissen

[CONTRADICTIONS.md](CONTRADICTIONS.md). Bundle `rejected_highlights`: `checkResource(true)` ⇒ Upload zwingend (**REJECTED**); Simulator = F20 (**REJECTED**).

---

## 10. Verbleibende Wissenslücken (priorisiert)

| P | Frage | Klasse | Nächster Messpunkt |
| --- | --- | --- | --- |
| P0 | **`rhmi_addActionEventHandler`** nach `initialize` unter Basic-ID5 vs **Musik-AM/RHMI-Identität** | **D** | F20 **0.2.10** Paar `id5-spotify-basic-rhmi` vs `id5-spotify-music-am`; Export **amAppId**, **amEventIdent**, **rhmiEventIdent**; nur Handler-Schritte |
| P1 | Repro ID5-Upload (#27 vs #26) | **D** | Wiederholung `id5-spotify-basic-rhmi` mit gleicher SAS/Byte-Paarung |
| P2 | ~~Digest-Liste lokal lesbar~~ | **B** | **Geschlossen** 24.12. (`C-RPKG-009`) — HU-interne Prüfung bleibt UNKNOWN |
| P3 | CACHED nach Upload (#28/#29) | **D** | **Geschlossen** als Autorisierungsbeleg: **REJECTED** (`C-RPKG-R04`) |
| P3 | Multimedia-Layout auf diesem F20 statt Spotify | **D** | Erzwingen `FORCE_AUDIOPLAYER` / ID4-Pfad und journalisieren |

**A/B in diesem Audit bearbeitet:** Layout-Auswahl, Inventar, B3-Zuordnung, Journal-Deduplizierung, XML-Struktur (Desk).

---

## 11. Konsequenzen Basic-Roadmap (0.2.5–0.3.0)

- **0.2.5:** Simulator/7T-Abnahme und UI-Layout **ohne** F20-Upload-Blocker fortsetzen (**empfohlen**).
- **0.3.0:** Separater Track „authorized RHMI bundle“ (eigene App-Id + Digest-gebundenes Paket) — **nicht** Minimal-XML unter `lab.idrive.basic` erwarten.
- Desk-Arbeit: XML/Model-IDs aus **Referenz-**DESCRIPTION ableiten, **ohne** OEM-Bytes zu kopieren.

---

## 12. Exit-Kriterien

| # | Kriterium | Status |
| --- | --- | --- |
| 1 | Quellenkatalog | erfüllt (§3 + evidence.md) |
| 2 | Ressourceninventur | erfüllt |
| 3 | DESCRIPTION-Vergleich | erfüllt (Struktur: 92 k vs 933 B; Basic eigenes Layout) |
| 4 | Source-Wire | erfüllt |
| 5 | Differentialmatrix | erfüllt |
| 6 | SAS/Digest-Einordnung | erfüllt |
| 7 | Widersprüche | erfüllt |
| 8 | Wissenslücken A+B | erfüllt |
| 9 | ta-assist check | erfüllt (repo-bekannte Legacy-Errors unverändert) |

---

## Lessons

- Session-Aggregate (`11× checkResource`) immer nach **Handle** auflösen, bevor Music-Claims formuliert werden.
- `rhmi_setResourceCached` in Lab-Journalen ersetzt nicht die interpretierte `checkResource`-Semantik — beide Ebenen trennen.
- Kumulative `remoting-journal.jsonl`-Exports nicht als unabhängige Sessions zählen.

---

## 13. Knowledge Feedback / Reuse

| Ziel | Änderung |
| --- | --- |
| `technologies/bmw-rhmi/SHEET.md` | TEXTDB/IMAGEDB-Extract **geschlossen** (Verweis A-2026-190); offene Digest-Liste bleibt |
| Bundles | Regeneriert via `ta-assist index` |

---

## 14. Antworten auf die Abschlussfragen

1. **Funktionierende Referenz-DESCRIPTION:** Spotify-Layout `spotify/rhmi/ui_description.xml` (92 085 B, SHA-256 `8e1d0b21…`, MD5 Cache `e9e31c31…`), Feld B3 + Dez-AAIdrive.

2. **Weitere Ressourcen:** `spotify/rhmi/bmw/texts.zip` (393 B), `images.zip` (162 483 B) — desk **PRESENT**, B3/Dec **cache hit**.

3. **November offen → Dezember:** TEXTDB/IMAGEDB-**Bytes/Größen**; DESCRIPTION im AAIdrive-Tree; instrumentiertes `resources-index.jsonl`.

4. **IMAGEDB/TEXTDB Nutzung:** Init-Paket Music; Runtime nutzt **IMAGEID/TEXTID** via `setData` (B3 H23). Basic-/Lab-Minimal **ohne** DB-Upload.

5. **Strukturelle Unterschiede:** Referenz ~900+ `id`-Attribute, NP-Spine Models 444–447; Basic 933 B, ~10 ids, eigenes Minimal-HMI (`BasicRhmiMinimal`) — kein OEM-Klon.

6. **Falsche/veraltete Annahmen:** Music-only 11 checks; Blob „fehlt im Repo“; fehlende TEXTDB/IMAGE als sofortige DESCRIPTION-Ablehnungsursache; Simulator=F20.

7. **Früheste Abweichung Basic vs Referenz am F20:** `_result_rhmi_checkResource` **false** (MISS), dann `_result_rhmi_setResource` **failed** — noch **kein** initialize (22.12.2026 0.2.4).

8. **Erklärungen Ablehnung:** **Gestützt:** Cache-Miss + korrekte Kit-Sequenz. **Ausgeschlossen als unmittelbar:** fehlende TEXTDB/IMAGEDB. **Offen:** exakter Digest-/Zertifikats-Mismatch (**HYPOTHESIS**).

9. **Offen nach Auswertung:** Lesbare Digest-Liste; erstes **autorisiertes** Upload-Paket am F20; CACHED→initialize für Basic.

10. **Nächste Messung (24.12.):** **0.2.10** Identitätsvergleich nach `initialize` — Handler-Outcomes only; nicht #28/#29 als Upload-Kontrolle.

11. **Basic 0.2.8–0.2.10:** ID5-**Upload** unter Spotify-APP-Leaf **feldbelegt** (#27); **READY/sichtbare ID5-Shell** unter `lab.idrive.basic.rhmi` **nicht** — Handler-Kante offen.

12. **RHMI-Entwicklung unabhängig von Freigabe?** **Ja** für UI/StateMachine/Simulator (**CLOSED**); F20-**Upload** braucht **APP-Leaf + Bytes** (**CLOSED**); F20-**READY** unter Basic-ID5 **offen** (`C-RPKG-015`).

---

## Entscheidungsempfehlung

**Weiterentwicklung Basic-RHMI auf Simulator und Desk mit der Minimal-DESCRIPTION; paralleler, separater Track für digest-gebundenes F20-Paket.** Keine Ressourcen von AAIdrive/OEM ins Basic-Repo übernehmen.

### Top-5 Folgemaßnahmen

1. F20-Testplan für **authorized** RHMI-Paket (nur nach klarer Zertifikats-/Digest-Quelle).
2. `rhmi-digest-matrix` an **lesbarer** Digest-Quelle (nicht nur ASCII-p7b) — Desk **B**.
3. Basic 0.2.5-Abnahme 7T/iDriveSim als Release-Gate **beibehalten**.
4. Music-Referenz-Inventar in idrivelab-Doku verlinken (ohne ZIP-Inhalt zu kopieren).
5. Nach erstem erfolgreichen `setResource`: Messung **CACHED → initialize → Handler** (ein Profil, eine Session).