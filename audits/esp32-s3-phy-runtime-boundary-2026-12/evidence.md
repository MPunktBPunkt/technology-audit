# Evidence — A-2026-138

Dieser Audit hat keine Platine geöffnet und keinen Capture erzeugt. Neue Datei ist nur der Link-Auszug.

| ID | What | Status | Where |
|----|------|--------|-------|
| `EVID-138-POLICY` | Kein Flash, kein serielles Öffnen, kein NVS-Lesen, kein neues CAP16 | FACT | dieser Bericht |
| `EVID-138-LINK` | `nm`/`objdump` des 0.3.7-ELF, SHA-256 und call8-Kanten | FACT / FIRMWARE | [evidence/link-iq-0.3.7.txt](evidence/link-iq-0.3.7.txt) |
| `EVID-138-PRIOR-137` | Hardware, Stack, Hashes 0.3.4 und 0.3.6, keine RF-Register in dem Inventar | FACT, früher | A-2026-137 |
| `EVID-138-PRIOR-HOLD` | Ein Offset-Tune, acht Dumps, Firmware 0.3.7 auf `.89` | FACT, früher | esp-iq `952ee6b`, `PLLHOLD.md` |
| `EVID-138-HOLD2` | Zweiter Offset-Tune, acht Dumps, derselbe Befehl, `.88` nicht geöffnet | FACT / LAB | esp-iq `85fe77c`, `PLLHOLD-2.md`, `pllhold-2.json` |
| `EVID-138-PRIOR-PLL` | Produkt- und Offset-Wörter, ein CW auf 0.3.2, Kanalabbildung | FACT, früher | A-2026-135, esp-iq `pll-probe/REPORT.md`, `BOUNDARY.md` |

`.88` bleibt das Image 0.3.4 aus A-2026-137. Es wurde hier nicht gelesen. `.89` trägt seit `952ee6b` die Firmware 0.3.7. Die Angabe „`.89` läuft 0.3.6“ ist der Stand vor diesem Flash.
