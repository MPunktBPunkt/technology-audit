# A-2026-138 — ESP32-S3 PHY/RF runtime access boundary

```yaml
id: esp32-s3-phy-runtime-boundary-2026-12
audit_id: A-2026-138
title: ESP32-S3 PHY/RF runtime access boundary
project_id: esp32-esp-iq
started: 2026-12-04
ended: 2026-12-04
status: evidence
profile: lab-tool
environment: desk
standard_version: "0.7.2"
product_repo: ESP32.esp-iq
technologies:
  - esp32-s3-silicon
  - esp32-undoc-iq-rx
related_audits:
  - esp32-system-inventory-2026-12
  - esp32-s3-rfpll-source-forensics-2026-12
  - esp32-s3-rfpll-basics-vco-2026-12
note: >
  Desk pass on esp-iq 952ee6b (firmware 0.3.7 ELF and map) plus the
  already published lab record. No board was opened, no new capture,
  no new firmware. .88 stays on 0.3.4 and was not touched.
```

Welche PHY- und RF-Zustände die bestehende Firmware bereits ausliest, welche Symbole im Image 0.3.7 nur gebunden sind, und welche Felder trotzdem keine belegte Funktion haben.

Narrative: [REPORT.md](REPORT.md). Claims: [claims.yaml](claims.yaml). Extract: [evidence/link-iq-0.3.7.txt](evidence/link-iq-0.3.7.txt).

## Ziel

Die Kette von der esp-iq-API bis zum IQ-Dump so weit schließen, wie das ohne externe RF-Messung geht. Kein RFPLL-Code in den Produktpfad. Keine Community-Registerdeutung als FACT.

## Scope

- Im Scope: aktueller `main` beider Repos, das lokale 0.3.7-ELF und die Link-Map, die schon vorhandenen Serial-Befehle und HTTP-Felder, die schon veröffentlichten Register- und CAP16-Reihen.
- Nicht im Scope: neues Flashen, Öffnen von `.88`, ein Frequenzraster, CAP20, eine Rauschkampagne, GPIO-Timing, ein Spektrumanalysator.

## Exit-Kriterien

| # | Kriterium | Status |
|---|-----------|--------|
| 1 | Link-Stand von `iq` 0.3.7 trennt Archiv, gebundenen Code und vom Sketch aufgerufene Symbole | met |
| 2 | Bereits veröffentlichte Läufe werden zitiert und nicht als neue Messung wiederholt | met |
| 3 | Registerfelder aus der Community-Liste bleiben unter FACT, solange die Funktion nicht belegt ist | met |
| 4 | Die Abschlussentscheidung nennt den nächsten Schritt ohne neue Produkt-API | met |

## Decision Trace

| Entscheidung | Benötigte Frage | Evidence-ID | Konsequenz |
|--------------|-----------------|-------------|------------|
| Kein neuer Lauf | Reicht der vorhandene Stand für die Grenze? | `EVID-138-POLICY` | Ja. Die Lücke ist die fehlende Laufzeitausgabe schon gebundener Symbole und ein zweiter gehaltener Tune, nicht ein neues Raster. |

## Kill-Kriterien

```text
NO JUSTIFIED KILL CRITERION
Begründung: Der Bericht klassifiziert den Zugang. Er testet keine neue RF-Hypothese.
Absolute Frequenz bleibt UNKNOWN.
```
