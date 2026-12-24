# RHMI Resource Package Inventory

Bezugsdatum: 2026-12-22. Status legend: **PRESENT** / **PARTIAL** / **MISSING** / **UNKNOWN** / **NOT_APPLICABLE**.

Y (expected count) follows **actual client paths** in source, not every asset variant on disk.

## 1. AAIdrive Music — Spotify layout (ID5 path, B3 + Dec F20 reference)

| Feld | Wert |
| --- | --- |
| Anwendung | `me.hufman.androidautoidrive.music` / labdbg |
| Auswahl | `MusicAppMode.supportsId5Playback()` → folder `spotify` |
| Y erwartet | 3 (DESC + TEXTDB + IMAGEDB BMW) |

| Resource-Typ | Herkunft | Datei | Relativer Pfad (AAIdrive) | Größe | SHA-256 | Cache-MD5 (wire) | Feld | Sim | Status | Evidence |
| --- | --- | --- | --- | ---: | --- | --- | --- | --- | --- | --- |
| DESCRIPTION | AAIdrive asset | ui_description.xml | spotify/rhmi/ | 92085 | `8e1d0b21f6d7d554683e341d47d57aa50768a81679d9846c2b02306dfefafd76` | `e9e31c31…` | cache hit B3 | idrivesim B3 fixture | PRESENT | EVID-DESK-AA-CARAPPS |
| TEXTDB | AAIdrive asset | texts.zip | spotify/rhmi/bmw/ | 393 | `075b21ee7693ccf289679a24ff9b5e3dbe380b132e9d5eab4d8866769fdfdbea` | `1a1f84fb…` | cache hit B3 | used in lab seq | PRESENT | EVID-B3-MUSIC-RES-3 |
| IMAGEDB | AAIdrive asset | images.zip | spotify/rhmi/bmw/ | 162483 | `bb927bab7d37519c0ee39f48e91c466e31165ff8ab5a5ec675c4cc7647733d40` | `0b010109…` | cache hit B3 | used in lab seq | PRESENT | EVID-F20-14-AA-RESIDX |
| WIDGETDB | — | — | — | — | — | — | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | Music path |
| p7b (meta) | AAIdrive asset | spotify.p7b | spotify/ | 7404 | — | — | not uploaded as RHMI zip | — | PRESENT (cert file) | EVID-DESK-AA-CARAPPS |

**Bilanz:** 3 / 3 runtime resources **PRESENT** at desk; **3 / 3** cache-hit on F20 B3 (no upload).

## 2. AAIdrive Music — Multimedia layout (ID4 fallback)

| Feld | Wert |
| --- | --- |
| Y erwartet | 3 (DESC + TEXTDB + IMAGEDB BMW) when multimedia folder selected |

| Resource-Typ | Datei | Größe | SHA-256 (DESC) | B3 F20 | Status |
| --- | --- | ---: | --- | --- | --- |
| DESCRIPTION | multimedia/rhmi/ui_description.xml | 86307 | `d29028f7830d353f…` (prefix) | **not observed** in B3 Music | PRESENT (desk only) |
| TEXTDB | multimedia/rhmi/bmw/texts.zip | 405 | `d7f27e5e22dc1677…` | not observed | PRESENT |
| IMAGEDB | multimedia/rhmi/bmw/images.zip | 118049 | `fe019ca268693d7b…` | not observed | PRESENT |

**Bilanz:** 3 / 3 **PRESENT** locally; **0 / 3** field use proven for this F20 session (B3 used Spotify layout).

## 3. iDrive Basic — `basic-minimal`

| Feld | Wert |
| --- | --- |
| Y erwartet | 1 (DESCRIPTION only per `BasicRhmiCatalog.profileMinimal`) |

| Resource-Typ | Datei | Größe | SHA-256 | F20 0.2.4 | iDriveSim 7T | Status |
| --- | --- | ---: | --- | --- | --- | --- |
| DESCRIPTION | rhmi_basic_minimal_description.xml | 933 | `7a68e6b55cf815c4464c97b3b66e91dcdedef76c40f7056e83541b2e1a737e7e` | miss → upload **reject** | ready | PRESENT |

**Bilanz:** 1 / 1 **PRESENT**; F20 **0 / 1** authorized install.

## 4. iDriveLab — LAB_MINIMAL (console asset)

| Resource-Typ | Datei | Größe | SHA-256 | F20 | Status |
| --- | --- | ---: | --- | --- | --- |
| DESCRIPTION | rhmi_minimal_description.xml | 930 | `b7224f4f962565b9143eeed19cd56183bad7fb5f212fb717dcbd91536bf6c5a0` | miss → reject (0.4.10) | PARTIAL (sim paths vary) |

**Bilanz:** 1 / 1 asset **PRESENT**; F20 freigabe **MISSING**.

## 5. Other AAIdrive car apps (desk only, no delta goal)

calendar, smartthings, bmwone, news, etc. under `carapplications/` — **PRESENT** on disk; B3 exercised subset on handles 21–25 (see SOURCE-WIRE-CORRELATION.md).

## Vollständigkeits-Übersicht

| Pfad | PRESENT desk | Proven F20 use | Upload needed @ F20 (observed) |
| --- | ---: | ---: | --- |
| Music spotify/bmw | 3/3 | 3/3 cache hit | 0 |
| Music multimedia/bmw | 3/3 | 0/3 | — |
| Basic minimal | 1/1 | 0/1 | 1 (failed) |
| iDriveLab minimal | 1/1 | 0/1 | 1 (failed) |