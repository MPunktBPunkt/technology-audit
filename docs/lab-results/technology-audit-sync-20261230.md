# Technology-audit — Synchronisation auf Wissensstand 30.12.2026

**Audit-Kampagne:** [A-2026-197](../audits/f20-aaidrive-cross-capture-sync-2026-12/README.md)  
**Primärquellen (iDriveLab, nicht dupliziert):**

- [Cross-Capture-Forensik](https://github.com/MPunktBPunkt/iDriveLab/blob/main/docs/lab-results/lab-results-20261230-f20-aaidrive-cross-capture-forensics.md)
- [Capture-Forensik Runde 2](https://github.com/MPunktBPunkt/iDriveLab/blob/main/docs/lab-results/lab-results-20261230-aaidrive-capture-forensics-round2.md)
- [Screen-Mirror Logging-Audit](https://github.com/MPunktBPunkt/iDriveLab/blob/main/docs/lab-results/lab-results-20261230-aaidrive-screen-mirror-logging-audit.md)
- [Feld-Paket + JSON](https://github.com/MPunktBPunkt/iDriveLab/tree/main/docs/examples/f20-field-20261230-aaidrive-hu-captures/)
- [capability-update-proposed.json](https://github.com/MPunktBPunkt/iDriveLab/blob/main/docs/examples/f20-field-20261230-aaidrive-hu-captures/capability-update-proposed.json) (**nicht angewendet**)

**Leitsatz:** SOURCE → PROTOCOL/SOURCE-CODE-FACT → F20 FIELD → INFERENCE → CAPABILITY. Keine Hochstufung ohne Feldnachweis. **Human-Observed ≠ Wire-Measured.**

---

## 1. Geprüfte Audits (Stichprobe vollständig, RHMI/AM/AV/CDS/Mirror)

| Audit | ID | Aktion |
|-------|-----|--------|
| `bmw-connected-analysis-coverage-2026-12` | A-2026-196 | Matrix + Claims ergänzt |
| `bmw-rhmi-imagedata-wire-2026-12` | A-2026-188 | Mirror/IMAGEDATA präzisiert, neue F20-Claims |
| `aaidrive-audio-transport-forensics-2026-12` | A-2026-192 | unverändert geschlossen (PCM REJECTED) |
| `aaidrive-audio-source-av-context-2026-12` | A-2026-193 | F20-Korrelation ergänzt |
| `bmw-rhmi-id5-post-ready-f20-2026-12` | A-2026-194 | Abgrenzung AAIdrive Music Shell |
| `bmw-rhmi-id5-events-entic-desk-2026-12` | A-2026-195 | IC/EntIC weiter UNKNOWN |
| `bmw-rhmi-connected-analysis-desk-2026-12` | — | Referenz BCA, keine F20-Hochstufung |
| `f20-idfrivelab-post-sas-cds-2026-12` | — | CDS observation layer bestätigt |
| `mybmw-tunnel-sas-transport-2026-12` | A-2026-187 | Transport-Trennung unverändert |
| **neu** `f20-aaidrive-cross-capture-sync-2026-12` | **A-2026-197** | Konsolidierung 30.12 |

Maschinenlesbar: [claim-change-matrix.yaml](../audits/f20-aaidrive-cross-capture-sync-2026-12/claim-change-matrix.yaml), [claims.yaml](../audits/f20-aaidrive-cross-capture-sync-2026-12/claims.yaml), [cross-audit-conflicts.yaml](../audits/f20-aaidrive-cross-capture-sync-2026-12/cross-audit-conflicts.yaml).

---

## 2. Neu als F20-MEASURED bestätigt (30.12 Captures)

**Music shell (RHMI handle 24)** — wiederholt über Spotify / YouTube / Audible:

| Modell | Semantik (Capture-Text + Forensik) |
|--------|-------------------------------------|
| 445 | Artist |
| 446 | Album |
| 447 | Titel |
| 451 | Laufende Position |
| 452 | Dauer |
| 456 | Cover **320×320** JPEG/PNG (`resourceData`) |
| 458 | Toolbar (`dataTable` + 65×51 PNGs 454/455) |
| 462 | Fortschritt |

**Quellpfade (Capture):** Spotify oft **MediaSession** ohne `am_registerApp` in Fenster; YouTube/Audible mit **`am_registerApp`**.

**AV (Spotify-Phase Capture 005):** `av_requestConnection` → granted → `AV_PLAYERSTATE_PLAY` auf **AV handle 1** — **kontextgebunden**, kein Negativbeweis für YouTube/Audible.

**CDS (Beobachtung):** `visibleContext` **50030** (Multimedia-Apps), **50062** (Screen Mirroring), `menuTitle` korreliert.

**Mirror-Steuerung (nicht Frame):** RHMI **handle 26**, Modelle **512/513/521/563**, CDS **50062** in `CAP-20261230-143542`.

---

## 3. HUMAN-OBSERVED (kein Wire-Fact)

- Screen Mirroring **sichtbar** auf F20-HU (Operator) — beweist **nicht** Modell/Transport.

---

## 4. UNKNOWN / LOGGER-GAP (bewusst nicht hochgestuft)

| Thema | Grund |
|-------|--------|
| Mirror **Frame-Transport** | Keine große IMAGEDATA-Serie in 143542; nomap ohne VirtualDisplay-Journal |
| Modell **531** als F20-Mirror | Nur SOURCE-DOCUMENTATION / historisch |
| ACK **targetModel/targetState** | BCA dokumentiert; F20 OPEN |
| LISTINDEX, VISIBLE property, State 18 / 570 | Nicht in 30.12-Captures belegt |
| AV YouTube/Audible | Nicht im kurzen Fenster ≠ „nutzen kein AV“ |
| InstrumentCluster / EntIC / MultimediaInfo | Struktur desk; F20-Wirkung OPEN |
| A2DP sustained media nach AV grant | Nicht gemessen |

**Logging-Infrastruktur (AAIdrive `252342d`):** `BINARY_PAYLOAD`, `MIRROR_CAPTURE`, `integrity.json` beweisen **Logger-Fähigkeit**, nicht F20-Mirror-Pfad.

---

## 5. Zurückgestuft / präzisiert (keine REJECTED außer bestehende PCM-Claims)

| Vorher (Risiko) | Nachher |
|-----------------|--------|
| „Model 531 = F20 mirror“ | **UNKNOWN** F20; SOURCE-DOC nur |
| „Model 515 = AM app list“ | **INFERENCE** (Korrelation Text ↔ Apps) |
| „Mirror funktioniert nicht“ (weil kein Wire) | **REJECTED** — widerspricht HUMAN-OBSERVED |
| „Nomap hat kein Mirror“ (Dec 14 Journal) | **FACT** nur für **Journal-Pfad**; HUD-Menü-Mirror separat |
| Nov addon ~216 KiB = Dec HUD mirror | **Nicht gleichsetzen** — zwei Pipelines |

---

## 6. REJECTED (unverändert / bestätigt)

- PCM-Audio über Etch/BCL (**A-2026-192**).
- **`kind=map`** HmiEvent = JPEG mirror (**C-RHMI-IMG-005**).

---

## 7. Widersprüche aufgelöst

Siehe [cross-audit-conflicts.yaml](../audits/f20-aaidrive-cross-capture-sync-2026-12/cross-audit-conflicts.yaml). Kerne:

1. **A-2026-188** Nov addon bursts vs **30.12** CDS-50062 ohne Bytes → **zwei Mirror-Kontexte**, nicht widersprüchlich.
2. **Handle 26** in Music-Captures (`triggerEvent` only) vs Mirror-Capture (`setProperty` 512/513) → **Handle-Reuse**, nicht „Mirror-Handle = immer Frames“.

---

## 8. Offene Forschungsfragen

1. **MIRROR-FRAME-CAPTURE** mit `MIRROR_CAPTURE` + A→B Phone-Inhalt  
2. **E22-ACK-TARGET**  
3. **MODEL-515** semantische Identität  
4. **STATE18-570 / SETSTATE**  
5. **VISIBLE** property runtime  
6. AV/IC/MultimediaInfo/Statusbar/Popup/LISTINDEX/FocusEvent  
7. Resource lifecycle bei **Capture nach** `rhmi_initialize`

---

## 9. Nicht vorgenommen

| Maßnahme | Warum |
|----------|--------|
| `capability-map.yaml` ändern | Auftrag: nur `capability-update-proposed.json` referenzieren |
| Capture-Rohdaten ins Audit-Repo | Bereits in iDriveLab referenziert |
| Sim/Desk → F20 hochstufen | Methodikverstoß |
| `generated/retrieval/*` neu generieren | Kein Generator-Lauf in diesem Auftrag — manuelle Claim-Updates |

---

## 10. Validierung

- YAML: `claims.yaml`, `claim-change-matrix.yaml`, `cross-audit-conflicts.yaml` per `python3 -c "import yaml; yaml.safe_load(open(...))"`
- Interne Links: Pfade unter `audits/` und `docs/lab-results/`
- **Kein** `capability-map` Diff

---

## Abschluss

Das Audit zählt **weniger** behauptete F20-Fakten als plausible Stories — und trennt **sichtbar** (Human) von **transportiert** (Wire). Nächster Gate: ein F20-`MIRROR_CAPTURE` mit unterscheidbaren Frame-Hashes oder explizitem `BINARY_PAYLOAD` auf Handle 26.