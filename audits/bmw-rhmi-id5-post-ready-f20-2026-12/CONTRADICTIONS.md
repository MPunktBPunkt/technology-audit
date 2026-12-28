# Widersprüche — A-2026-191

| Aussage | Quelle A | Quelle B | Primärevidenz | Bewertung | Korrektur |
| --- | --- | --- | --- | --- | --- |
| Browse navigation state **12** | Gesamtbericht §3.2 Tabelle | `ui_description.xml` `hmiState id="16"` für Browse-Liste 554 | EVID-IL-ID5-UI-DESC vs EVID-IL-MENU-LAB-GESAMT | **WIDERSPRUCH dokumentiert** | XML State **16** für Browse; Queue State **12** (`C-ID5-POST-006`) |
| `CONTROLS_WORK=true` nach Toolbar | Run **#38** Operator (0.2.15) | Run **#42** Operator (0.2.16.1 E22 F20) | EVID-IL-LAB-38 vs EVID-IL-LAB-42 | **beide FIELD** — kein Widerspruch der Wire | Unterschiedlicher Modus/Session; nicht vermischen |
| `ackSent=false` ⇒ kein ACK gesendet | Export metadata #42 | DEBUG_WIRE ACKs in längerer Timeline | EVID-F20-26-BASIC-ID5-42 | **Metadaten irreführend** | Debug-ACKs existieren; Produkt-ACK für 201/204 fehlt (`C-ID5-POST-R01`) |
| Handler nach initialize immer UNKNOWN | A-190 `C-RPKG-015` | #33/#34 READY mit `actionId=-1` | EVID-IL-LAB-33/34 | **teil-SUPERSEDED** | Fehlendes `actionId` widerlegt; Rest UNKNOWN (`C-ID5-POST-S01`) |
| Menü-Lab Listen FIELD auf F20 ≥0.2.17 | CHANGELOG 0.2.18+ Features | Kein F20-Export vc≥69 in Kampagne | EVID-IL-CHANGELOG-MENU-LAB | **SCOPE** | Nur CODE/DESK bis neue Feldmessung (`C-ID5-POST-007`) |
| App-Lauf **39** = E22-**#39** | `run39-einzeldruck-clarification` | E22-ACTION-RESEARCH #39 Plan | EVID-IL-LAB-39-CLARIFY | **getrennt halten** | E22-#39 normativ noch OPEN (`C-ID5-POST-009`) |
| **616/154 @ State 23 sichtbar** | `mission-RHMI-IMG-616-154` operator JA @ 19:09Z | Feldbericht 28.12. Operator **NEIN**; RS-001 nur WIRE_CONFIRMED | EVID-IL-LAB-28 vs EVID-F20-28-INBOX-616-MISSION-REPLAY | **WIDERSPRUCH** | Feldbericht + FM-Session morgens; Replay-Ordner **127.0.0.1** nicht als FIELD (`C-ID5-POST-R04`, `C-ID5-POST-016`) |
| **Listenwahl → Titel ohne Host** | `mission-RHMI-LIST-SELECT-STATE24` operator JA @ 19:09Z (instant) | Feldbericht: keine Reaktion; `list_select_auto_reaction` NOT_DEPLOYED | EVID-IL-LAB-28 vs EVID-F20-28-STATE24-LISTS | **WIDERSPRUCH** | Afternoon APK ohne Handler-Bytecode; Replay nicht Feld (`C-ID5-POST-R06`, `C-ID5-POST-017`) |
| Toolbar HU sichtbar in manifest | `EXP-STATE24-TOOLBAR` manifest `classification.UNKNOWN` | `hu-observation.json` operator JA | EVID-F20-28-STATE24-TOOLBAR | **aufgelöst** | Operator-Datei maßgeblich (`C-ID5-POST-027`) |
| Menü-Lab nie F20 | `C-ID5-POST-007` @ e0d1461 | 0.3.12 vc88 State-24 Feld 28.12. | EVID-IL-LAB-28-STATE24-FIELD | **teil-SUPERSEDED** | `C-ID5-POST-007` historisch; `C-ID5-POST-S02` für 0.3.12 |