# A-2026-195 — Evidence

## Primary DESCRIPTION (iDriveLab, in git)

| Item | Path |
|------|------|
| Full ID5 Spotify layout | `iDriveLab/app-basic/src/main/assets/rhmi/id5/ui_description.xml` |
| SHA-256 | `8e1d0b21f6d7d554683e341d47d57aa50768a81679d9846c2b02306dfefafd76` (92 085 B) |
| Events block | lines ~665–674 (`popupEvent` 1/5, `actionEvent` 2/3, events 4–8) |
| `instrumentCluster` | line ~664, id **146** |
| `linkAction` | ids **641**, **642**, models **571**, **572** |
| Second `pluginApp` | `basecoreLink0` ~1847–1862 |

Verification method: structural XML parse / line inspection on research host 2026-12-29.

## BMWConnectedAnalysis (web, 2026-12-29)

| File | URL |
|------|-----|
| `rhmi-events.md` | https://github.com/BimmerGestalt/BMWConnectedAnalysis/blob/main/docs/rhmi-events.md |
| `rhmi-resources.md` | https://github.com/BimmerGestalt/BMWConnectedAnalysis/blob/main/docs/rhmi-resources.md |

Relevant excerpts: `multimediaInfoEvent` / instrument cluster; `instrumentCluster` element; `EntICPlaylist` / `EntICDetails` `modelType` on `raListModel`.

## IDriveConnectKit (desk layout fixture)

| Item | Path |
|------|------|
| Reference layout with IC + 8 events | `~/projects/IDriveConnectKit/core/src/jvmTest/resources/ui_layout.xml` |
| EntIC modelTypes | models **7** (`EntICPlaylist`), **74** (`EntICDetails`) |

Shows BMW-generic pattern; IDs differ from Spotify production DESCRIPTION.

## AAIdrive (SOURCE-CODE corroboration)

| Topic | Path |
|-------|------|
| IC + multimediaInfo + statusbar | `~/projects/AAIdrive/app/src/main/java/.../carapp/music/GlobalMetadata.kt` |
| EntIC row adapter (7 columns) | `showQueue()` → `RaListModel.RHMIListAdapter<MusicMetadata>(7, …)` |
| Tests expecting EntICPlaylist on use case | `~/projects/AAIdrive/.../music/MusicAppTest.kt` (mock server data) |

Note: Production Spotify XML uses `useCaseModel` **536** and `playlistModel` **535**; test constants may reference other handle layouts.

## B3 reference wire (not iDriveLab)

| Item | Path |
|------|------|
| Gate B RHMI music forensics | `~/projects/bt-analyzer/docs/evidence/FIELD_B3_GATEB_20261121T112446Z/forensic/rhmi_music/` |
| `setData` 536 = `EntICPlaylist` | `RHMI_SETDATA_CATALOG.jsonl` offset 317041 |
| Timeline narrative | `B3_RHMI_MUSIC_FORENSIC_TIMELINE.md` |

Prior audit: [bmw-rhmi-music-handle23-field-2026-11-21](../bmw-rhmi-music-handle23-field-2026-11-21/).

## iDriveLab consumer docs (post-audit digest)

| Document | Role |
|----------|------|
| `docs/basic/RHMI-FIELD-PRIORITIES.md` | P0–P3 field order, IC-A/IC-B |
| `docs/basic/ID5-DESCRIPTION-MAP.md` | Event table + IC slot map |
| `docs/basic/RHMI-PROTOCOL-REFERENCES.md` | §10–11 normative cross-links |

Related desk audit: [A-2026-194](../bmw-rhmi-connected-analysis-desk-2026-12/) (combinedAction, LISTINDEX, properties).

## Explicit non-claims

- F20 NBT Evo enables connected-app instrument cluster output for `lab.idrive.basic` (**OPEN**).
- `linkAction` navigate/call works for Multimedia registration identity (**OPEN**).
- `setData` on 540/539 without `triggerEvent` is visible on IC (**OPEN**).
- EntICDetails (**534**) column semantics (**OPEN**, claim C-ID5-IC-007).