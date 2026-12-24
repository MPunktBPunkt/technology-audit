# Evidence — bmw-rhmi-resource-package-differential-2026-12

| ID | Record | Status |
| --- | --- | --- |
| EVID-B3-RHMI-DESC-E9E31C31 | B3 Handle 23 DESCRIPTION MD5/size; idrivesim `music_description.json` | pass |
| EVID-B3-RHMI-H23-MAP | Handle 23 ↔ `me.hufman.androidautoidrive.music` | pass |
| EVID-B3-CHECKRESOURCE-11 | bt-analyzer `RHMI_HMI_EVENTS.json` — 11× `rhmi_checkResource` TX | pass |
| EVID-B3-MUSIC-RES-3 | bt-analyzer `RHMI_MUSIC_UI_STATE_MACHINE.md` — H23 DESC/TEXTDB/IMAGEDB cache hit | pass |
| EVID-DESK-AA-CARAPPS | AAIdrive `app/src/main/assets/carapplications/` hashes (desk inventory) | pass |
| EVID-DESK-AA-MUSIC-LAYOUT | AAIdrive `MusicAppService.kt` / `MusicAppMode.kt` layout selection | pass |
| EVID-F20-14-AA-RESIDX | `~/idrive-lab/inbox/aaidrive-lab-20261214-151108/rhmi/resources-index.jsonl` | pass |
| EVID-F20-14-AA-JOURNAL | `aaidrive-lab-20261214-150421` + `151108` `remoting-journal.jsonl` (deduped sessions) | pass |
| EVID-F20-14-AA-SAS-150421 | AAIdrive post-SAS capabilities 176 (prior audit) | pass |
| EVID-F20-15-IL-174135 | iDriveLab 0.4.1 RHMI reject (prior audit) | pass |
| EVID-F20-17-IL-080345 | iDriveLab 0.4.10 LAB_MINIMAL miss → setResource failed | pass |
| EVID-F20-22-BASIC-024 | iDriveLab `lab-results-20261222-f20-basic-0.2.4-checkresource.md` | pass |
| EVID-F20-22-BASIC-7T | iDriveSim / idrivelab `lab-results-20261222-basic-7t-idrivesim-tunnel.md` | pass |
| EVID-DESK-BASIC-DESC | `idrivelab/app-basic/.../rhmi_basic_minimal_description.xml` | pass |
| EVID-DESK-IL-MINIMAL | `idrivelab/app/.../rhmi_minimal_description.xml` | pass |
| EVID-DESK-RHMI-DIGEST-MATRIX | `idrivelab` @ `9b62b71`: W0 MATCH/NO_MATCH on bundled Spotify vs Smartthings APP leaves | pass |
| EVID-BG-RHMI-CHECKRESOURCE | Audit A-2026-101 `rhmi_setResourceCached` semantics | pass |
| EVID-F20-24-BASIC-ID5-25 | `~/idrive-lab/inbox/basic-menu/run-1798106792161-25-*.json` multimedia-reference reject | pass |
| EVID-F20-24-BASIC-ID5-26 | `~/idrive-lab/inbox/basic-menu/run-1798106824322-26-*.json` id5-spotify-basic-rhmi fail | pass |
| EVID-F20-24-BASIC-ID5-27 | `~/idrive-lab/inbox/basic-menu/run-1798106910668-27-*.json` ID5 upload + initialize OK | pass |
| EVID-F20-24-BASIC-ID5-28 | `~/idrive-lab/inbox/basic-menu/run-1798106974483-28-*.json` cache + handler fail | pass |
| EVID-F20-24-BASIC-ID5-29 | `~/idrive-lab/inbox/basic-menu/run-1798107022027-29-*.json` cache + handler fail | pass |
| EVID-IL-RHMI-GESAMTBERICHT-2412 | iDriveLab `docs/lab-results/lab-results-20261224-rhmi-gesamtbericht.md` | pass |
| EVID-IL-RHMI-EVIDENCE-2412 | iDriveLab `docs/basic/RHMI-EVIDENCE.md` @ 0.2.10 | pass |
| EVID-IL-LAB-BASIC-ID5-2412 | iDriveLab `docs/lab-results/lab-results-20261224-f20-basic-028-id5.md` | pass |

## EVID-B3-CHECKRESOURCE-11

Source: `/home/martin/projects/bt-analyzer/docs/evidence/FIELD_B3_GATEB_20261121T112446Z/forensic/rhmi_music/RHMI_HMI_EVENTS.json`

Desk parse (2026-12-22): 11 phone→HU `rhmi_checkResource` — **not** Music-only.

| Handle | App (B3 map) | Type | Size (B) | MD5 (wire) |
| --- | --- | --- | ---: | --- |
| 21 | calendar | DESCRIPTION | 13598 | `e35cd2f1…` |
| 21 | calendar | TEXTDB | 7195 | (partial in json) |
| 21 | calendar | IMAGEDB | 1576 | (partial) |
| 22 | readout | DESCRIPTION | 13943 | `431f598b…` |
| 23 | **music** | DESCRIPTION | 92085 | `e9e31c31…` |
| 23 | **music** | TEXTDB | 393 | `1a1f84fb…` |
| 23 | **music** | IMAGEDB | 162483 | `0b010109…` |
| 24 | mapview | DESCRIPTION | 85586 | `b8b9b370…` |
| 24 | mapview | IMAGEDB | 119338 | `06805f73…` |
| 25 | screenmirror | DESCRIPTION | 85586 | `b8b9b370…` |
| 25 | screenmirror | IMAGEDB | 119338 | `06805f73…` |

Session counters in `expected/session.json` are **multi-app**; only rows with handle **23** belong to Music.

## EVID-B3-MUSIC-RES-3

`RHMI_MUSIC_UI_STATE_MACHINE.md`: all three Music checks return **True**; **0×** `rhmi_setResource` on handle 23 in B3 capture.

## EVID-DESK-AA-CARAPPS

AAIdrive @ `18a19de` (local tree). Spotify vs multimedia `ui_description.xml`:

| Path | Bytes | MD5 |
| --- | ---: | --- |
| `spotify/rhmi/ui_description.xml` | 92085 | `e9e31c31110680e13b7a112a7d77eb55` |
| `multimedia/rhmi/ui_description.xml` | 86307 | `d43cd5f870661886f94dc96a348f19d0` |
| `spotify/rhmi/bmw/texts.zip` | 393 | `1a1f84fb6bf6504db2494dd274a72efc` |
| `spotify/rhmi/bmw/images.zip` | 162483 | `0b010109a0fd4f3c7aced4fd0b4dcbd9` |

B3 Music wire fingerprints match **spotify/bmw**, not multimedia.

## EVID-DESK-AA-MUSIC-LAYOUT

`MusicAppService.onCarStart`: `supportsId5Playback()` → `CarAppAssetResources(..., "spotify")`, else `"multimedia"`.  
`MusicAppMode.supportsId5Playback()` uses ID4 detection + Spotify version heuristics (`MusicAppMode.kt`).

## EVID-F20-14-AA-RESIDX / EVID-F20-14-AA-JOURNAL

`resources-index.jsonl`: music DESCRIPTION 92085, TEXTDB 393, IMAGEDB 162483 (two timestamps = two music bootstraps).

Journal instrumentation logs **`rhmi_setResourceCached`** (client helper), not raw `rhmi_checkResource`:

- Session `150421` (147 lines): 1× music create → **3×** setResourceCached (DESC/TEXT/IMAGE).
- Session `151108` cumulative (323 lines): **2×** music bootstraps → **6×** setResourceCached total; **includes** events from first session — count **once per distinct `ts` block**, not 6 as independent field sessions.

No `setResource` failure lines; `rhmi_initialize` observed per music bootstrap.

## EVID-F20-22-BASIC-024

Field Basic **0.2.4** / handle **21**: `checkResource` DESCRIPTION **miss** (`result=false`, `resultKind=BOOL`) → `setResource` → `setResource failed.` (~56 ms) → `initialize` **not** attempted. Profile `basic-minimal` ships **DESCRIPTION only** (`BasicRhmiCatalog.kt`).

## EVID-DESK-RHMI-DIGEST-MATRIX

Runs **2026-12-22** (pre-repair tool): ASCII scrape → **UNREADABLE** (exit 3) — superseded as *sole* negative for list readability.

Runs **2026-12-24** on iDriveLab `main` `9b62b71` (`tools/rhmi-digest-matrix.py` reads each X.509 leaf; digest OID `1.3.6.1.4.1.513.59.4.2` from **APP** leaf only):

| APP leaf | Serial | ID5 DESCRIPTION / TEXTDB / IMAGEDB |
| --- | --- | --- |
| Spotify `sas-app-spotify.p7b` | 0x5865 | **MATCH** / **MATCH** / **MATCH** |
| Smartthings `sas-app.p7b` | 0x36A7 | **NO_MATCH** / **NO_MATCH** / **NO_MATCH** |

Assets: `app-basic/src/main/assets/rhmi/id5/` (92085 / 393 / 162483 B; SHA-256 per `RHMI-EVIDENCE` E17/E18).  
`SAS.Digests.WidgetDatabases` still **UNREADABLE** in all sampled leaves (irrelevant for ID5 triplet).

## EVID-F20-24-BASIC-ID5-27 (gold path)

Export `run-1798106910668-27-…json`, app **0.2.8**, profile `id5-spotify-basic-rhmi`, `rhmiMetaAppId=lab.idrive.basic.rhmi`, `sasAppAsset=secrets/sas-app-spotify.p7b`.

Steps (operator summary): MISS×3 → `setResource` OK×3 → `initialize` OK → `addHmiEventHandler` OK → `addActionEventHandler` **HU_EXCEPTION** → `rhmiPhase=FAILED`, `VIEW_OPENED=false`.

## EVID-F20-24-BASIC-ID5-25

`multimedia-reference` + Smartthings SAS: `checkResource` DESCRIPTION MISS → `setResource` → HU text **setResource failed.** — no `initialize`.

## EVID-F20-24-BASIC-ID5-26

Same profile as #27; DESCRIPTION `setResource failed.` after MISS (contrast #27 — repro **OPEN**).

## EVID-F20-24-BASIC-ID5-28 / EVID-F20-24-BASIC-ID5-29

After #27 cache priming: `checkResource` **CACHED**×3, `initialize` OK, same **HU_EXCEPTION** on `addActionEventHandler`. **Not** authorization re-tests (`C-RPKG-013`, `C-RPKG-R04`).

## Desk synthesis (no raw inbox in git)

| ID | Path |
| --- | --- |
| EVID-IL-RHMI-GESAMTBERICHT-2412 | `iDriveLab/docs/lab-results/lab-results-20261224-rhmi-gesamtbericht.md` |
| EVID-IL-LAB-BASIC-ID5-2412 | `iDriveLab/docs/lab-results/lab-results-20261224-f20-basic-028-id5.md` |
| EVID-IL-RHMI-EVIDENCE-2412 | `iDriveLab/docs/basic/RHMI-EVIDENCE.md` |

## Transfer limits (evidence)

- All FIELD rows: BMW F20 NBT Evo lab car, Dec 2026, myBMW tunnel where stated.
- No PKCS#7 digest lists or raw SAS blobs copied into this audit repo.
- AAIdrive / idrivelab inbox paths on research host; not vendored into git.