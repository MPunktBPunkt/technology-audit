# Widersprüche — A-2026-191

| Aussage | Quelle A | Quelle B | Primärevidenz | Bewertung | Korrektur |
| --- | --- | --- | --- | --- | --- |
| Browse navigation state **12** | Gesamtbericht §3.2 Tabelle | `ui_description.xml` `hmiState id="16"` für Browse-Liste 554 | EVID-IL-ID5-UI-DESC vs EVID-IL-MENU-LAB-GESAMT | **WIDERSPRUCH dokumentiert** | XML State **16** für Browse; Queue State **12** (`C-ID5-POST-006`) |
| `CONTROLS_WORK=true` nach Toolbar | Run **#38** Operator (0.2.15) | Run **#42** Operator (0.2.16.1 E22 F20) | EVID-IL-LAB-38 vs EVID-IL-LAB-42 | **beide FIELD** — kein Widerspruch der Wire | Unterschiedlicher Modus/Session; nicht vermischen |
| `ackSent=false` ⇒ kein ACK gesendet | Export metadata #42 | DEBUG_WIRE ACKs in längerer Timeline | EVID-F20-26-BASIC-ID5-42 | **Metadaten irreführend** | Debug-ACKs existieren; Produkt-ACK für 201/204 fehlt (`C-ID5-POST-R01`) |
| Handler nach initialize immer UNKNOWN | A-190 `C-RPKG-015` | #33/#34 READY mit `actionId=-1` | EVID-IL-LAB-33/34 | **teil-SUPERSEDED** | Fehlendes `actionId` widerlegt; Rest UNKNOWN (`C-ID5-POST-S01`) |
| Menü-Lab Listen FIELD auf F20 ≥0.2.17 | CHANGELOG 0.2.18+ Features | Kein F20-Export vc≥69 in Kampagne | EVID-IL-CHANGELOG-MENU-LAB | **SCOPE** | Nur CODE/DESK bis neue Feldmessung (`C-ID5-POST-007`) |
| App-Lauf **39** = E22-**#39** | `run39-einzeldruck-clarification` | E22-ACTION-RESEARCH #39 Plan | EVID-IL-LAB-39-CLARIFY | **getrennt halten** | E22-#39 normativ noch OPEN (`C-ID5-POST-009`) |