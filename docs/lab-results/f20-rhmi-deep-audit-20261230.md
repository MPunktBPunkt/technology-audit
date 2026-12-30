# F20 RHMI — Forensische Tiefenanalyse & Technology-Audit (30.12.2026)

**Audit:** [A-2026-198](../audits/f20-rhmi-deep-audit-2026-12/README.md)  
**Basis-Commits:** iDriveLab `f53bfd7` · technology-audit (dieser Commit) · AAIdrive `99f3eea`/`252342d` (Research Capture)  
**Scope:** BMW F20 / NBT Evo / ID5-RHMI — **getrennt:** iDrive Basic (`lab.idrive.basic`) · iDrive Lab (`lab.idrive.console`) · AAIdrive labdbg (`me.hufman.androidautoidrive.labdbg`) · Desk/Sim

Maschinenlesbar: [claims.yaml](../audits/f20-rhmi-deep-audit-2026-12/claims.yaml) · [evidence-matrix.yaml](../audits/f20-rhmi-deep-audit-2026-12/evidence-matrix.yaml) · [contradiction-table.yaml](../audits/f20-rhmi-deep-audit-2026-12/contradiction-table.yaml)

**Developer-READMEs wurden in diesem Auftrag nicht geändert** — siehe [deferred-doc-updates.md](../audits/f20-rhmi-deep-audit-2026-12/deferred-doc-updates.md).

---

## 1. Executive Summary

Am 30.12.2026 liegt eine **zweischichtige** Beweislage vor:

1. **F20-MEASURED (AAIdrive labdbg):** Musik-Shell Handle **24**, CDS-Kontexte, Mirror-**Steuer**-Shell Handle **26** (512/513/563/511), **BINARY_PAYLOAD**-Logger auf Musik-Payloads (`CAP-20261230-161554`), Spotify-AV in **`005`**, fehlendes AV in **`161554`** (fenstergebunden).
2. **UNKNOWN (zentral):** **Mirror-Frame-Transport** zum HUD — trotz LOGGER-CAPABILITY und teils HUMAN-OBSERVED Sichtbarkeit.
3. **SOURCE-DOCUMENTATION:** Modell **531**, E22 **targetModel/targetState**-ACK-Kette, State **18**-Semantik für **570** (Basic/BCA-Katalog, AAIdrive-Tests).
4. **INFERENCE:** Modell **515** ↔ AM-App-Liste (Text korreliert, kein direkter AM→515-Nachweis).
5. **REJECTED:** `result=ok` = HU akzeptiert; fehlende Mirror-Payload = „Mirror kaputt“; „Binary-Logger kann grundsätzlich keine Bilder“ (nach 161554).

**Vier Mirror-Ebenen** bleiben getrennt: **CDS-Kontext** · **Mirror-Control-Shell** · **Frame-Transport** · **sichtbares HUD-Ergebnis (Capture/Human)**.

---

## 2. Neue gesicherte F20-Erkenntnisse (seit Vormittag `01e11e7`)

| ID | Befund | Klasse | Capture/Quelle |
|----|--------|--------|----------------|
| D1 | `BINARY_PAYLOAD` 194×, 16 unique SHA, max ~16,7 KiB auf **456** 320×320 JPEG | MEASURED | 161554 |
| D2 | `integrity` artifact-path bug; Sidecars dennoch vorhanden | MEASURED | 161554 |
| D3 | Mirror 161427/143542: identische 512/513-Strings, `frameStats.frames=0` | MEASURED | 161427, 143542 |
| D4 | **propertyId 3 (VISIBLE)** auf Handle 24 in Spotify-Capture (`rhmi_setProperty`) | MEASURED (wire) | 161554 |
| D5 | **propertyId 6 (LIST_COLUMNWIDTH)** `"57,0,10,*"` auf component 70 | MEASURED (wire) | 161554 |
| D6 | ACK **329**: 4× `success=false`, 1× `success=true` | MEASURED | 161554 |
| D7 | Spotify-Evening: MediaSession **com.spotify.music**, **0** `av_*` im Fenster | MEASURED | 161554 |

Musik-Shell-Map 445–462 (Handle 24) bleibt wie A-2026-197 — durch **161554** erneut bestätigt.

---

## 3. Korrigierte frühere Aussagen

Siehe [contradiction-table.yaml](../audits/f20-rhmi-deep-audit-2026-12/contradiction-table.yaml). Kern:

- **Logger kann keine Binärdaten** → **REJECTED** (161554).
- **Handle 26 fehlt** → **REJECTED** (161427, 143542, 161554 nur `triggerEvent` auf 26 während Musik).
- **`result=ok` ⇒ HU-Wirkung** → **REJECTED** (nur Etch-RPC).
- **Fehlende Mirror-Bytes ⇒ Mirror defekt** → **REJECTED** (Capture-Horizont offen).

Nicht korrigiert zu MEASURED: **531**, **mirror.frame.transport**, **515=AM-Liste**, **570 sichtbar auf F20**.

---

## 4. Screen Mirroring — Tiefenanalyse

### A1 — F20-CDS-Kontext (MEASURED)

In **161427**, **143542**: `hmi.graphicalContext` mit `visibleContext` **50062**, `menuTitle` **Screen Mirroring**, `appType` **4** (aus CDS-JSON in `capture.jsonl`).  
Zusätzlich **Media/Radio** (`visibleContext` **20**) vor/nach Navigation.

**Beweist:** HU-Beobachtungsschicht korreliert mit Mirror-Menü — **nicht** Frame-Inhalt, **nicht** Permission-Status allein.

Widget `GFXIDENTIFIER_INVALID`, Focus/Enabled-Flags in CDS — **MEASURED** als JSON-Felder; semantische HUD-Wirkung **UNKNOWN**.

### A2 — RHMI Mirror-Control-Shell (MEASURED)

Handle **26**, einmalige Burst (161427):

| modelId | Inhalt | Wire |
|---------|--------|------|
| 511 | int 0 | `rhmi_setData`, `result=ok` |
| 513 | `Screen mirroring not ready` | string |
| 512 | `Grant mirroring permission` | string |
| 563 | resourceId/imageId **122** | |

**AAIdrive MusicAppTest** (SOURCE) definiert Test-Konstanten `INPUT_RESULT_MODEL=512`, Queue-Image **531** — das erklärt **512** als App-/DESCRIPTION-Layout-ID, **nicht** automatisch HUD-Mirror-Frames.

Strings **nicht** in iDriveLab-Repo gefunden → **wahrscheinlich Add-on/App-RHMI** (INFERENCE); Wire-Herkunft **AAIdrive rhmi_sync** (MEASURED).

`rhmi_triggerEvent` auf 26 danach: **MEASURED**; keine weiteren 512/513-Updates in 38 s.

**Klassifikation `result=ok`:** **MEASURED** RPC-Erfolg · HUD/Frame **UNKNOWN**.

### A3 — Frame-Transport (UNKNOWN)

| Pfad | F20-Evidenz |
|------|-------------|
| `IMAGEDATA` / große JPEG auf Mirror-Modell | **nicht** in 161427, 143542; **531** **0** Treffer in allen Dec-30-Captures |
| `BINARY_PAYLOAD` auf Handle 26 | **0** (161554: 194× nur Handle **24**) |
| `MIRROR_FRAME` event type | implementiert in AAIdrive `ResearchCapture.recordMirrorPhase` (FACT code); **nicht** in 161427/143542 JSONL |
| VirtualDisplay / FrameUpdater | AAIdrive SOURCE (`FrameUpdater.kt` → `RaImageModel`) — **kein** F20-Korrelat in Captures |

**Schluss:** Frame-Transport liegt **außerhalb des beobachteten Pfads** oder nutzt Modell/Kanal, der in den Dec-30-Fenstern **nicht** aktiv war — **nicht** „Mirror sendet keine Frames“.

### Logger vs. Transport (getrennt)

| Ebene | Stand |
|-------|--------|
| LOGGER-CAPABILITY | **MEASURED** (161554) |
| RHMI-CAPTURE-COVERAGE | Mirror-Permission-UI **ja**; VirtualDisplay-Journal **nomap: nein** (historisch) |
| ACTUAL-MIRROR-TRANSPORT | **UNKNOWN** |
| F20-VISIBLE-RESULT | **HUMAN-OBSERVED** (separat); nicht in 161427 JSONL |

### Gezielter MIRROR-FRAME-CAPTURE (P0)

Siehe [next-experiments.md](../audits/f20-rhmi-deep-audit-2026-12/next-experiments.md) § P0-1: `MIRROR_CAPTURE` mode, HU sichtbar, Phone A/B/C, Korrelation `sha256`↔sichtbare Änderung.

---

## 5. E22 ACK — Tiefenanalyse

**161554:** `rhmi_ackActionEvent` Wire-Args **4 Parameter** (handle, actionId, confirmId, success) — **kein** targetModel/targetState in JSONL (MEASURED absence in logger output).

**329:** HU `rhmi_onActionEvent` mit map arg key `1` → int (5,4,3…) · ACK **`success=false`** dominierend · ein **`success=true`**.

**005:** ACK-Profil anderer actionIds (278, 334, …) — überwiegend `success=true`.

**SOURCE-DOCUMENTATION:** BCA CombinedAction → targetModel/targetState vor ACK.

**Frage:** Bedeutung von `success` = Wire-ACK vs. HU semantische Aktion — **UNKNOWN** ohne Zielmodell-Logging und ohne korrelierte `setState`/sichtbare HU-Änderung.

**Test P0-2:** E22-ACK-TARGET mit explizitem `targetModelId`/`targetStateId` (Basic Debug-RPC unterstützt optional — **FACT** `RhmiDebugCommandRouter.kt`); Journal + Capture.

---

## 6. State18 / Model 570

| Quelle | Aussage | Klasse |
|--------|---------|--------|
| `Id5DescriptionCatalog` (Basic) | **570 → hmiState 18** | FACT (DESCRIPTION catalog in repo) |
| `RhmiPidriveLab` / Tests | State24 **enthält nicht** 570 | FACT (code) |
| F20 captures **005**, **161554** | **2–4** `setData` auf **570**, dataTable/IMAGEDATA-Zellen | MEASURED (sparse) |
| State24 Menü-Lab Feld | 570 Layout **≠** CustomActions [IMAGEDATA,∅,Text] | MEASURED (separate sessions, Basic path) |

**REJECTED (scoped):** „570 ist einfach State24-sichtbar“ ohne State-18-Navigation.

**UNKNOWN:** F20 CustomActions-Render mit **570** nach `triggerEvent(6)→18`.

**P0-3:** STATE18-570-TEST (Basic Capability-Lab / SETSTATE-VERIFY).

---

## 7. VISIBLE / Properties

| Property ID | AAIdrive/BCA | F20 wire (161554) | F20 HUD effect |
|-------------|--------------|-----------------|----------------|
| 1 ENABLED | SOURCE-DOC | MEASURED (viele) | UNKNOWN |
| 2 SELECTABLE | SOURCE-DOC | MEASURED | UNKNOWN |
| 3 VISIBLE | SOURCE-DOC | MEASURED (26×) | UNKNOWN |
| 6 LIST_COLUMNWIDTH | SOURCE-DOC | MEASURED (`57,0,10,*`) | UNKNOWN |

**iDrive Basic Debug-RPC:** `rhmi_set_property` in **allowlist** (`RhmiDebugCommandRouter.kt`) — **FACT**.

Mission-Formulierung „nicht vollständig instrumentiert“ ist **veraltet** für Debug-Build-RPC — präzisieren zu: **F20-Wirkung und Menü-UI-Abdeckung UNKNOWN**, nicht „RPC fehlt“ (**REJECTED** pauschal).

**P1:** VISIBLE-PROPERTY-Test über Debug-RPC + ObservedSession + Capture.

---

## 8. Model 515 / AM

**161554 Zeitachse:**

- 16:15:54 — `am_sync`: nur **Audible** registered  
- 16:16:14 — `media_sessions`: Spotify + Audible; **515** zeigt *Audible* → *Audible \| Spotify*  
- 16:16:14 — `spotifyExcludedFromAm` **false → true** (seq 114 in `capture.jsonl`; gleiche Sekunde wie Spotify in **515**)  
- **Kein** `am_registerApp` für Spotify

**005:** Spotify ohne AM-Register; AV **MEASURED**; 515 mit Spotify-Label **MEASURED**.

**515 = AM-App-Liste:** bleibt **INFERENCE**.

**P1:** MODEL-515-REMOVE (App hinzufügen/entfernen vs. 515-Zeilen).

---

## 9. AV / MediaSession

| Capture | MediaSession | AV Etch | Klasse |
|---------|--------------|---------|--------|
| **005** | Spotify | requestConnection + PLAY | MEASURED |
| **161554** | Spotify (ab 16:16:14) | **0** events | MEASURED (window) |
| **161427** | — | 0 | MEASURED |

**Schluss:** Spotify kann **RHMI+MediaSession ohne AV im selben Fenster** — **MEASURED**. „Spotify nutzt kein AV“ **REJECTED**.

A2DP / sustained media: **UNKNOWN** (A-2026-192/193 unverändert).

---

## 10. Research-Capture-Infrastruktur

**AAIdrive `99f3eea`/`252342d` (FACT from code):**

- `BINARY_PAYLOAD`, `ResearchCaptureBinaryClassifier`, `frame-stats.json`, `integrity.json`
- `MIRROR_CAPTURE` mode + `MIRROR_FRAME` events + `recordMirrorPhase`
- VirtualDisplay `frameId` hook (transport-centric binary)

**Coverage-Grenzen (MEASURED/INFERENCE):**

- Erfasst: `RHMI_DATA`/`CALL`, CDS, ACK phases, binary from **logged** `resourceData` encoders
- Schwach: ACK **target**-Felder; möglicher Mirror-Pfad ohne `ResearchCaptureValueCodec`-Hook
- **161554** `CAPTURE_ARTIFACT_REFERENCE_BUG`: Pfadpräfix — Interpretation von `integrity` **≠** „bytes missing“

---

## 11. Observed-State-Model (iDrive Basic)

**FACT:** `RhmiObservedStateStore` — requested ≠ observed; disconnect → UNKNOWN; kein `rhmiGetData`-Readback.

**FACT:** `debugSetStateRequestDoesNotSetObservedState` (unit test).

**Mirror:** separates `RhmiMirrorObservedSession` — ingest von Menu/Stream/ACK — **FIELD** für Basic debug, **nicht** in AAIdrive-Captures.

**Warnung:** Observed-State zeigt **App-Rekonstruktion**, nicht HU-Ground-Truth — audit-konform solange als **OBSERVATION** klassifiziert.

---

## 12. Evidence Matrix

Vollständig: [evidence-matrix.yaml](../audits/f20-rhmi-deep-audit-2026-12/evidence-matrix.yaml).

| Capability | F20 | Desk | Source | Status |
|------------|-----|------|--------|--------|
| music.shell.handle24.models445-462 | MEASURED | partial | AAIdrive | MEASURED |
| logger.binary_payload | MEASURED | — | AAIdrive 252342d | MEASURED |
| mirror.cds.50062 | MEASURED | — | CDS | MEASURED |
| mirror.control.512_513 | MEASURED | — | captures | MEASURED |
| mirror.frame.transport | — | — | BCA/AAIdrive | **UNKNOWN** |
| mirror.model531 | — | tests | AAIdrive test const | **UNKNOWN** F20 |
| e22.ack.target_model_state | — | BCA | BCA | **UNKNOWN** F20 |
| e22.ack.success_semantics | partial wire | — | 161554 | **UNKNOWN** |
| lists.state18.model570 | sparse wire | FACT catalog | Basic/BCA | **UNKNOWN** F20 UI |
| properties.visible wire | MEASURED | RPC FACT | captures | UNKNOWN HUD |
| am.model515_semantics | — | — | — | **INFERENCE** |
| av.spotify | MEASURED 005 | FACT code | 005 vs 161554 | **context-dependent** |

---

## 13. Open Questions

1. Welcher RHMI-Modell/Handle transportiert **Mirror-Frames** auf F20 nomap?
2. Entspricht **512/513** dem Smartthings-Add-on RHMI oder Musik-Shell-Kollision?
3. Was triggert **ACK 329** `success=false` vs. `true`?
4. Wird **targetModel** jemals auf F20-Etch gesendet (nicht nur logged)?
5. **570** unter State **18** — exaktes Zellenlayout vs. CustomActions-Referenz?
6. **VISIBLE** property 3 — HUD-Sichtbarkeit korreliert?

---

## 14. Priorisierte nächste Experimente

**P0:** MIRROR-FRAME-CAPTURE · E22-ACK-TARGET · STATE18-570-VERIFY  
**P1:** VISIBLE-PROPERTY · MODEL-515-REMOVE · IC/MultimediaInfo/Statusbar

Details: [next-experiments.md](../audits/f20-rhmi-deep-audit-2026-12/next-experiments.md)

---

## 15. Technology-Audit

Formal campaign **A-2026-198** mit [claims.yaml](../audits/f20-rhmi-deep-audit-2026-12/claims.yaml).  
Supersedes **keine** Capability-Map automatisch — [capability-update-proposed.json](../audits/f20-rhmi-deep-audit-2026-12/capability-update-proposed.json) nur Vorschläge.

---

## 16. Vorgeschlagene spätere Dokumentänderungen

Liste: [deferred-doc-updates.md](../audits/f20-rhmi-deep-audit-2026-12/deferred-doc-updates.md)

---

## Leitfrage (Antwort)

**Was ist am F20 heute beweisbar?** Musik-Shell Wire, CDS Mirror-Kontext, Mirror-Status-Strings auf Handle 26, BINARY-Logger für Musik-Bilder, kontextgebundenes Spotify-AV (005), Spotify ohne AV-Fenster (161554).

**Was nur Source/Sim?** 531-Mirror-Fullscreen, E22 target ACK chain, CustomActions-Layout-Referenz.

**Was testen?** Mirror-Frame mit A/B/C-Inhalt; ACK mit target; State18+570 mit SETSTATE-Verify.