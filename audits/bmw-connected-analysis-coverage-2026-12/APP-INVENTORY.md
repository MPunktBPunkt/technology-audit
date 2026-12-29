# APP-INVENTORY — Known Apps / basecores

Source: BMWConnectedAnalysis `known-apps.md` @ `9e96ac6` — **SOURCE-DOCUMENTATION-FACT**. SAS digest SHA256 values are **certificate-bound**, not F20 measurements.

## Android 3rd-party basecore DESCRIPTION templates

| Category | Version tag | SHA256 (prefix) | Notable features |
|----------|-------------|-----------------|------------------|
| Multimedia | id4/id5/id6 v1 | 2cba25a | Call, EntICPlaylist, Input, Navigate, Record |
| Multimedia | v2 | d29028f | Call, EntICPlaylist, Input, Navigate |
| Multimedia | id4 v3 | d8dcd4c | … |
| Multimedia | id5/id6 v3 | 8e1d0b2 | **audioHmiState**, Call, EntICPlaylist, … |
| OnlineServices | v1–v3 | aaade0b…af247e2 | Similar matrix |
| Radio | v1–v3 | af99c08…9928f4d | Similar matrix |

## Android 3rd-party apps (named)

| App | Basecore | Notes | Our audit coverage |
|-----|----------|-------|-------------------|
| Spotify | Multimedia v3 | Standard ID5 shell reference | A-2026-191, IMAGEDB inventory |
| SmartThings Classic | OnlineServices v2 | | Partial (SAS merge A-2026-186) |
| iHeartRadio | Radio v3 | | Desk only |
| Pandora | Radio v1 | G11/G12 restriction in BCA | Desk only |

## BMW Connected Android built-ins

BMWOne (Map, Navigate, Popup), Calendar, News, Online Search, Twitter, Wikilocal, Analyzer, Audioplayer — see BCA table. **F20 relevance:** template features (Map, readout, EntIC) drive mission backlog; per-app F20 **UNKNOWN**.

## iOS apps (IPA resources)

Audible, Glympse, Pandora, Spotify, Stitcher, TuneIn — different SAS scheme (`authentication.md`). Not used on current F20 lab phone path.

## iDriveLab profiles (not BCA Known Apps)

| Profile | RHMI leaf | Relation to BCA |
|---------|-----------|-----------------|
| `id5-spotify-basic-rhmi` | `lab.idrive.basic.rhmi` | Spotify v3-derived DESCRIPTION |
| `id5-basic-lab` | lab shell | Custom DESCRIPTION |
| `id5-mirror-lab` | mirror leaf | **Not** in BCA — research profile |

**Gap:** No unified machine registry linking package → SAS CN → RHMI meta → models; this inventory is **desk**; propose `known-apps.yaml` extension in a future tooling pass.