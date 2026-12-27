# IMAGEDB Icon Inventory — ID5 Spotify/BMW RHMI bundle

**Stand:** 2026-12-27 · **Scope:** nur dieses konkrete IMAGEDB (`images.zip`), nicht „BMW global“.

Normative Rekonstruktion: `idrivelab/tools/rhmi-imagedb-inventory.py` gegen das gebündelte Asset.

## 1. Scope

Dieser Icon-Pool beschreibt **ausschließlich** den untersuchten IMAGEDB der RHMI-Ressource im iDriveLab-ID5-Spotify-Referenzpaket (gleiches Triplet wie AAIdrive Music `spotify/rhmi/bmw` laut [A-2026-190](../../audits/bmw-rhmi-resource-package-differential-2026-12/) / F20-Run #27).

**Nicht behaupten:** globaler BMW-Icon-Pool, F20 hat immer diese IDs, unreferenzierte IDs sind automatisch HU-tauglich.

## 2. Source resources

| Artefakt | Pfad (iDriveLab) | Bytes | SHA-256 |
|----------|------------------|------:|---------|
| DESCRIPTION | `app-basic/src/main/assets/rhmi/id5/ui_description.xml` | 92 085 | `8e1d0b21f6d7d554683e341d47d57aa50768a81679d9846c2b02306dfefafd76` |
| TEXTDB | `app-basic/src/main/assets/rhmi/id5/bmw/texts.zip` | 393 | `075b21ee7693ccf289679a24ff9b5e3dbe380b132e9d5eab4d8866769fdfdbea` |
| IMAGEDB | `app-basic/src/main/assets/rhmi/id5/bmw/images.zip` | 162 483 | `bb927bab7d37519c0ee39f48e91c466e31165ff8ab5a5ec675c4cc7647733d40` |
| Inventar | `app-basic/src/main/assets/rhmi/id5/inventory.json` | — | Fingerprints wie oben |
| Fokus (Lab) | `app-basic/src/main/assets/rhmi/id5/focus.json` | — | `focusEventId=6` → `audioHmiState` **24** |

AAIdrive-Spiegel (Desk): `~/projects/AAIdrive/app/src/main/assets/carapplications/spotify/rhmi/bmw/images.zip` — gleiche Größe/Fingerprint wie oben (**INFERENCE** aus B3/190, hier nicht erneut byte-verglichen).

## 3. Inventory summary

| Kennzahl | Wert | Evidenz |
|---------:|-----:|---------|
| PNG-Einträge in `images.zip` | **32** | **FACT** (Zip-Listing + Parser) |
| in DESCRIPTION per `imageId="…"` an `imageIdModel` referenziert | **12** IDs | **FACT** (XML-Parse) |
| in IMAGEDB, aber ohne statische `imageId`-Referenz | **20** IDs | **FACT** |
| `imageIdModel` gesamt | 32 | **FACT** |
| davon ohne festes `imageId` (runtime-leer) | 9 (443, 460, 461, 616–621) | **FACT** |

**Korrektur zu früheren „30 Icons“-Notizen:** das Zip enthält **32** Dateien (`147.png` … `162.png`, `1000.png` … `1015.png`).

Überwiegend **65×51** Graustufen-Masken (`mode=L`); Ausnahmen: **147**/**148** große RGBA-Hintergründe, **162** farbiges Logo **57×57**, **157**/**1010** **57×51**, **1011**/**1012** **65×50**.

## 4. Complete image table

SHA-256 pro PNG: JSON-Ausgabe des Tools (`--json`). Spalte **Runtime-setzbar?** bezieht sich auf **neue** Zuweisung per `rhmi_setData` an ein **leeres** `imageIdModel` — nicht darauf, ob die ID statisch schon in der DESCRIPTION vorkommt.

<!-- TABLE:START — regenerate via idrivelab/tools/rhmi-imagedb-inventory.py --markdown -->

| imageId | bytes | size | mode | referenziert? | Runtime-setzbar? | visuelle Beschreibung | Evidenz |
|--------:|------:|------|------|---------------|------------------|------------------------|---------|
| 147 | 41932 | 200×200 | RGBA | nein | POTENTIELL / nur per leeres imageIdModel + Feldtest | visuell: große RGBA-Hintergrundgrafik, konzentrische Bögen (200×200) | FACT |
| 148 | 66409 | 320×320 | RGBA | nein | POTENTIELL / nur per leeres imageIdModel + Feldtest | visuell: große RGBA-Hintergrundgrafik, konzentrische Bögen (320×320) | FACT |
| 149 | 1523 | 65×51 | P | ja | NEIN / statisch in DESCRIPTION | visuell: schräge CD-/Scheiben-Silhouette | FACT |
| 150 | 352 | 65×51 | L | nein | POTENTIELL / nur per leeres imageIdModel + Feldtest | visuell: Häkchen / Checkmark | FACT |
| 151 | 422 | 65×51 | L | ja | NEIN / statisch in DESCRIPTION | visuell: Personenkopf-/Profil-Silhouette | FACT |
| 152 | 694 | 65×51 | L | nein | POTENTIELL / nur per leeres imageIdModel + Feldtest | visuell: Shuffle-Pfeile mit Häkchen darunter | FACT |
| 153 | 354 | 65×51 | L | ja | NEIN / statisch in DESCRIPTION | visuell: beamed Doppel-Musiknote | FACT |
| 154 | 296 | 65×51 | L | ja | NEIN / statisch in DESCRIPTION | visuell: Lautsprecher mit drei horizontalen Listenbalken | FACT |
| 155 | 356 | 65×51 | L | ja | NEIN / statisch in DESCRIPTION | visuell: Lupe / Suchsymbol | FACT |
| 156 | 309 | 65×51 | L | ja | NEIN / statisch in DESCRIPTION | visuell: Einzelnote mit drei Listenbalken | FACT |
| 157 | 1179 | 57×51 | L | ja | NEIN / statisch in DESCRIPTION | visuell: offenes Buch mit Textzeilen (rechte Seite) | FACT |
| 158 | 897 | 65×51 | L | ja | NEIN / statisch in DESCRIPTION | visuell: Personensilhouette mit zwei Funkbögen oben | FACT |
| 159 | 582 | 65×51 | L | ja | NEIN / statisch in DESCRIPTION | visuell: kreuzende Pfeile nach rechts (Shuffle-Glyphe) | FACT |
| 160 | 330 | 65×51 | L | ja | NEIN / statisch in DESCRIPTION | visuell: Skip-Back (Balken + hohles Dreieck links) | FACT |
| 161 | 321 | 65×51 | L | ja | NEIN / statisch in DESCRIPTION | visuell: Skip-Forward (hohles Dreieck rechts + Balken) | FACT |
| 162 | 1254 | 57×57 | RGBA | ja | NEIN / statisch in DESCRIPTION | visuell: grüner Kreis mit schwarzen Schallwellen (Spotify-Markenlogo) | FACT |
| 1000 | 281 | 65×51 | L | nein | POTENTIELL / nur per leeres imageIdModel + Feldtest | visuell: drei horizontale abgerundete Balken (Listen/Hamburger) | FACT |
| 1001 | 23542 | 65×51 | L | nein | POTENTIELL / nur per leeres imageIdModel + Feldtest | visuell: Medien-Stapel / Scheibe im Rechteckrahmen | FACT |
| 1002 | 23268 | 65×51 | L | nein | POTENTIELL / nur per leeres imageIdModel + Feldtest | visuell: nicht einzeln desk-verifiziert | UNKNOWN |
| 1003 | 23423 | 65×51 | L | nein | POTENTIELL / nur per leeres imageIdModel + Feldtest | visuell: nicht einzeln desk-verifiziert | UNKNOWN |
| 1004 | 23535 | 65×51 | L | nein | POTENTIELL / nur per leeres imageIdModel + Feldtest | visuell: nicht einzeln desk-verifiziert | UNKNOWN |
| 1005 | 23589 | 65×51 | L | nein | POTENTIELL / nur per leeres imageIdModel + Feldtest | visuell: nicht einzeln desk-verifiziert | UNKNOWN |
| 1006 | 23540 | 65×51 | L | nein | POTENTIELL / nur per leeres imageIdModel + Feldtest | visuell: nicht einzeln desk-verifiziert | UNKNOWN |
| 1007 | 23464 | 65×51 | L | nein | POTENTIELL / nur per leeres imageIdModel + Feldtest | visuell: Repeat-Loop mit Häkchen am rechten Ende | FACT |
| 1008 | 610 | 65×51 | L | nein | POTENTIELL / nur per leeres imageIdModel + Feldtest | visuell: Repeat-One (Pfeil-Loop mit Ziffer 1) | FACT |
| 1009 | 23588 | 65×51 | L | nein | POTENTIELL / nur per leeres imageIdModel + Feldtest | visuell: nicht einzeln desk-verifiziert | UNKNOWN |
| 1010 | 1120 | 57×51 | L | nein | POTENTIELL / nur per leeres imageIdModel + Feldtest | visuell: nicht einzeln desk-verifiziert | UNKNOWN |
| 1011 | 465 | 65×50 | L | nein | POTENTIELL / nur per leeres imageIdModel + Feldtest | visuell: nicht einzeln desk-verifiziert | UNKNOWN |
| 1012 | 463 | 65×50 | L | nein | POTENTIELL / nur per leeres imageIdModel + Feldtest | visuell: nicht einzeln desk-verifiziert | UNKNOWN |
| 1013 | 23490 | 65×51 | L | nein | POTENTIELL / nur per leeres imageIdModel + Feldtest | visuell: nicht einzeln desk-verifiziert | UNKNOWN |
| 1014 | 23417 | 65×51 | L | nein | POTENTIELL / nur per leeres imageIdModel + Feldtest | visuell: nicht einzeln desk-verifiziert | UNKNOWN |
| 1015 | 23397 | 65×51 | L | nein | POTENTIELL / nur per leeres imageIdModel + Feldtest | visuell: zwei horizontale Loop-Pfeile (Repeat aus) | FACT |

<!-- TABLE:END -->

## 5. DESCRIPTION references (imageIdModel)

Statische Zuweisung: `<imageIdModel id="MODEL" imageId="ID"/>`. Toolbar bindet über `imageModel="MODEL"` am `<button>`.

### Entry / Menü

| Komponente | imageIdModel | imageId | TEXTDB |
|------------|-------------:|--------:|--------|
| `entryButton` 145 (Multimedia) | 640 | **162** | textId 163 → „Spotify“ |
| `entryButton` 656 (OnlineServices) | 658 | **162** | textId 163 |

**FACT:** Menü-Icon **162** (farbiges Spotify-Logo) ist Teil der signierten DESCRIPTION — nicht frei durch beliebiges PNG ersetzbar ohne neuen Resource-Digest ([SAS/RHMI](../../audits/bmw-rhmi-resource-package-differential-2026-12/)).

### `audioHmiState` 24 — sichtbare ID5-Shell (Fokus State 24)

| Toolbar-Button | imageIdModel | statische imageId |
|----------------|-------------:|------------------:|
| 644 | 465 | 154 |
| 645 | 467 | 155 |
| 646 | 469 | 156 |
| 647 | 471 | 157 |
| 648 | 473 | 158 |
| 649 | 475 | 159 |

Zusätzlich **461** (`statusBarImageModel`) — **ohne** festes `imageId` → runtime-leer.

Feld **MEASURED:** Toolbar-Druck/Select für alle sechs Tasten (#38, 25.12.); Default-Icons sichtbar mit obigen IDs (**INFERENCE** aus Fokus 24 + statisches XML, nicht Einzel‑Icon‑Screenshot‑Hash).

### `toolbarHmiState` 10 — acht Toolbar-Icons

Buttons **49–56** → Modelle **496–510** mit imageIds **154–161** (wie State-24-Set plus Skip-Back/Forward).

Weitere statische Modelle **476–478**, **485–487** → **151 / 149 / 153** (derzeit ohne `imageModel`-Button-Binding in geparsten Usages).

### `toolbarHmiState` 23 — Runtime-Toolbar

- **8** `<button>`-Elemente; **6** mit `imageModel` **616–621**.
- Modelle **616–621**: `<imageIdModel …/>` **ohne** `imageId`-Attribut → **FACT:** runtime per `rhmi_setData` (IMAGEID) befüllbar, ohne DESCRIPTION-Bytes zu ändern.
- Buttons **650**, **651**: nur Tooltip, kein `imageModel`.
- `entryButton` 656 nutzt weiter **statisches** 658→**162**.

### Toolbar-Button-Anzahl (**keine** feste „6“-Grenze)

| State | Typ | Buttons gesamt | davon mit Icon-Modell |
|------:|-----|---------------:|----------------------:|
| 24 | `audioHmiState` | 6 | 6 |
| 10 | `toolbarHmiState` | 8 | 8 |
| 23 | `toolbarHmiState` | 8 | 6 |

**REJECTED:** „RHMI erlaubt genau sechs Toolbar-Icons.“

**FACT:** Eine **neue** Button-Anzahl in **eigener** DESCRIPTION ändert Digest/SHA → SAS `setResource failed` (iDriveLab E6/E18, 24.12.).

## 6. Runtime image models (leere imageIdModel)

| Modell | Verwendung | Feldstatus |
|-------:|------------|------------|
| 443 | nur definiert | UNKNOWN |
| 460 | nur definiert | UNKNOWN |
| 461 | `statusBarImageModel` in State 24 | TEST PENDING |
| 616–621 | Toolbar State 23, Buttons 139–144 | TEST PENDING |

**INFERENCE:** Jede **vorhandene** IMAGEDB-`imageId` kann über 616–621 getestet werden, unabhängig von statischer Referenzierung — bis F20-Bestätigung **UNKNOWN**.

AAIdrive `MusicImageIDsSpotify` mappt u. a. Shuffle **152/159**, Repeat **1007/1008/1015**, Checkmark **150** — **INFERENCE** aus Quellcode, nicht HU-Feld für Basic.

## 7. Referenced vs. unreferenced IDs

**Referenziert (12):** `149, 151, 153, 154, 155, 156, 157, 158, 159, 160, 161, 162`

**Nicht statisch referenziert (20):** `147, 148, 150, 152, 1000–1015`

**REJECTED:** „Unreferenziert ⇒ frei und überall darstellbar.“ Nur **Vorhandensein** im Zip ist belegt; HU-Akzeptanz über runtime-Modelle ist **TEST PENDING**.

## 8. Evidence classification

| Klasse | Aussagen |
|--------|----------|
| **FACT** | 32 PNGs; Größen/Modi; XML-Referenzen; State 10/23/24 Button-Zahlen; leere Modelle 616–621 |
| **MEASURED** | (noch keine) runtime `IMAGEID`-Tests für unreferenzierte IDs oder State 23 |
| **INFERENCE** | Nutzbarkeit vorhandener IDs über 616–621; AAIdrive-ID-Konstanten für Repeat/Shuffle |
| **UNKNOWN** | visuelle Form 1002–1006, 1009–1014; HUD-Verhalten State 23/461 |
| **REJECTED** | globale BMW-30/6-Icon-Mythen; freie Entry-Button-PNGs ohne autorisiertes Pack |

## 9. Runtime test plan (P0 Lab)

**Ziel:** Nachweisen, ob ein vorhandenes IMAGEDB-Bild unabhängig von statischer Referenzierung über ein **leeres** `imageIdModel` sichtbar wird.

**Vorgehen:**

1. SAS-konformes Upload des **unveränderten** Triplets (Digest wie `inventory.json`).
2. Navigation zu `toolbarHmiState` **23** (nicht Standard-Fokus 24).
3. `rhmi_setData` **IMAGEID** auf Modelle **616–621** mit Kandidaten:
   - bekannte Toolbar-IDs **154–159**
   - unreferenziert: **147, 148, 150, 152, 1000–1015** (Schwerpunkt **1000–1005**, **1007/1008/1015**)
4. Journal: `remoting-journal.jsonl` + HU-Screenshot.

**Ergebnis-Spalte:** bis Feldtest nur **UNKNOWN / TEST PENDING**.

## 10. Transfer limits

- Statische `entryButton`/`imageIdModel`-Zuweisungen sind digest-gebunden ([bmw-sas-auth](../bmw-sas-auth/SHEET.md)).
- **RaImageModel** + `IMAGEDATA` bleibt separat (Screen-Mirror, Listenzeilen) — ersetzt nicht Entry-Icon ohne DESCRIPTION-Wechsel.
- **AM**-Icons (`am_registerApp`) sind ein anderer Pfad — siehe iDriveLab `DEVELOPER-RHMI-GRAPHICS.md` §10.2; nicht Gegenstand dieses IMAGEDB.

## 11. Provenance / regeneration

```bash
cd ~/projects/idrivelab
./tools/rhmi-imagedb-inventory.py --markdown    # Tabelle
./tools/rhmi-imagedb-inventory.py --json        # inkl. per-PNG SHA-256
```

Praktische Nutzung / Menü-Lab: [ID5-DESCRIPTION-MAP](https://github.com/MPunktBPunkt/idrivelab/blob/main/docs/basic/ID5-DESCRIPTION-MAP.md) (iDriveLab).

## 12. Cross-links

- RHMI Sheet: [SHEET.md](SHEET.md)
- Resource/SAS: [bmw-rhmi-resource-package-differential-2026-12](../../audits/bmw-rhmi-resource-package-differential-2026-12/)
- Graphics overview: [idrivelab `DEVELOPER-RHMI-GRAPHICS.md`](https://github.com/MPunktBPunkt/idrivelab/blob/main/docs/DEVELOPER-RHMI-GRAPHICS.md)