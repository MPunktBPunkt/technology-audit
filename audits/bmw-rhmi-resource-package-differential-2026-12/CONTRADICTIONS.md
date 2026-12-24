# Widersprüche und SUPERSEDED Interpretationen

| Aussage | Quelle A | Quelle B | Primärevidenz | Bewertung | Korrektur |
| --- | --- | --- | --- | --- | --- |
| Music uses 86 307 B multimedia DESCRIPTION on F20 | multimedia asset size | B3 MD5 `e9e31c31` = spotify 92 085 B | EVID-B3-CHECKRESOURCE-11 + EVID-DESK-AA-CARAPPS | **A falsch für B3** | B3 = Spotify layout; multimedia = fallback path only |
| 907 ID attributes = 643 unique IDs | Marketing shorthand | XML count: 907 `id` attrs, 643 distinct values | spotify ui_description.xml parse | **consistent** | Both numbers correct, different measures |
| 11× checkResource = Music only | old summaries | Handle 21–25 split | EVID-B3-CHECKRESOURCE-11 | **SUPERSEDED** | Music = 3/11 |
| Handle 21/22 confusion | early fixtures | B3 map 21=calendar 22=readout | A-2026-114 README | **use ADDENDUM map** | Do not swap |
| Cache hit = upload freigabe | informal | checkResource true ⇒ skip setResource | A-2026-101, B3 | **PARTIAL** | Hit = HU had bytes; separate from SAS digest proof |
| W0 NO in digest matrix vs UNREADABLE | older logs | rhmi-digest-matrix exit 3 on p7b | EVID-DESK-RHMI-DIGEST-MATRIX | **SUPERSEDED label** | Treat as UNREADABLE list, not NO_MATCH |
| rhmi-digest-matrix permanently UNREADABLE (C-RPKG-H01) | A-2026-190 22.12. | PKCS#7 per-leaf parse 24.12. MATCH/NO_MATCH | EVID-DESK-RHMI-DIGEST-MATRIX | **SUPERSEDED** | List readability closed desk; H01 → **INFERENCE** |
| Basic cannot upload ID5 triplet | basic-minimal 0.2.4 | #27 Spotify SAS + ID5 OK×3 | EVID-F20-24-BASIC-ID5-27 | **SCOPE SPLIT** | minimal layout vs ID5 + APP leaf (`C-RPKG-005` vs `C-RPKG-010`) |
| #28/#29 prove Smartthings auth | menu profiles removed 0.2.10 | CACHED×3 after #27 only | EVID-F20-24-BASIC-ID5-28/29 | **REJECTED** (`C-RPKG-R04`) | Cache ≠ upload authorization |
| Spotify-SAS ⇒ READY under Basic | SAS digest MATCH desk | #27 initialize OK then handler FAIL | EVID-F20-24-BASIC-ID5-27 | **REJECTED** (`C-RPKG-R03`) | Upload ≠ READY |
| Whitelist alone causes reject | dev docs | also need correct AM/SAS slot | C-POST-RHMI-007 notes | **PARTIAL** | Reject observed; digest pairing **INFERENCE** (`C-RPKG-H01`) |
| Simulator pass ⇒ F20 pass | idrivesim 7T | F20 reject | EVID-F20-22-BASIC-7T vs 024 | **REJECTED transfer** | Sim does not model whitelist |
| TEXTDB/IMAGEDB still unknown bytes | A-2026-114 open Nov | Dec resources-index + AAIdrive assets | EVID-F20-14-AA-RESIDX | **SUPERSEDED** | Sizes/hashes closed; vehicle digest list still open |
| Test asset = field asset | test/resources v3 name | B3 = spotify main asset | EVID-DESK-AA-CARAPPS | **PARTIAL** | Same hash as spotify/rhmi; test copy not separate proof |
| 151108 journal = new session only | operator note | manifest cumulative | EVID-F20-14-AA-JOURNAL | **SUPERSEDED counting** | Dedupe per bootstrap timestamp |

Historische Messungen (B3 raw, 0.2.4 log timestamps) unverändert; nur Interpretationen mit Status **SUPERSEDED** / **REJECTED** wo oben markiert.