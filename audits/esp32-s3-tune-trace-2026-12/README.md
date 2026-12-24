# A-2026-139 — Zeitaufgelöster Tune-Trace eines Offset-Aufrufs

```yaml
id: esp32-s3-tune-trace-2026-12
audit_id: A-2026-139
title: Zeitaufgelöster Tune-Trace eines Offset-Aufrufs
project_id: esp32-esp-iq
started: 2026-12-04
ended: 2026-12-04
status: evidence
profile: lab-tool
environment: lab
standard_version: "0.7.2"
product_repo: ESP32.esp-iq
technologies:
  - esp32-s3-silicon
  - esp32-undoc-iq-rx
related_audits:
  - esp32-s3-phy-runtime-boundary-2026-12
  - esp32-s3-rfpll-basics-vco-2026-12
  - esp32-system-inventory-2026-12
note: >
  Ein Lauf auf .89 mit Firmware 0.3.8. Eine set_chanfreq(2412, 0)
  und eine set_rf_freq_offset(0, 2405, 0), dann zwei CAP16 ohne
  weiteren Tune. .88 wurde nicht geöffnet. Der Produktpfad CAP16
  ist unverändert.
```

Was sich während eines einzelnen `set_rf_freq_offset(0, 2405, 0)` an den gelesenen Bytes und im CAP16 ändert, und was davon nach dem Aufruf stillsteht.

Narrative: [REPORT.md](REPORT.md). Claims: [claims.yaml](claims.yaml).

## Ziel

Den einen Aufruf zeitlich auflösen. Keine Testmatrix. Keine Produktintegration. Keine absolute RF-Frequenz.

## Scope

- Im Scope: ein Lauf auf `.89`, die Registerliste aus dem Auftrag, zwei CAP16 mit den PLLHOLD-Parametern, der Funktionszeiger-Log nur für die Dauer von `set_rf_freq_offset`.
- Nicht im Scope: ein Frequenzraster, CAP20, `.88`, ein Spektrumanalysator, eine Änderung von `capture()`.

## Exit-Kriterien

| # | Kriterium | Status |
|---|-----------|--------|
| 1 | Die Sequenz S0–S12 ist mit Gerätezeit und den gelesenen Bytes protokolliert | met |
| 2 | Der Schreiblog des Offset-Aufrufs ist entweder vorhanden oder als UNKNOWN begründet | met |
| 3 | Die Entscheidungsfrage zu stabilem W/Cap bei verändertem IQ ist aus diesem Lauf beantwortet | met |
| 4 | Keine absolute Hertz-Zahl und kein 512-Schritte-Scan als FACT | met |

## Decision Trace

| Entscheidung | Benötigte Frage | Evidence-ID | Konsequenz |
|--------------|-----------------|-------------|------------|
| Ein Lauf, kein Raster | Reicht ein gehaltener Offset-Aufruf, um Drift und Suche zu trennen? | `EVID-139-RUN` | Für diesen Aufruf ja. Der 1791-Bin-Versatz der alten CW bleibt ein anderer Vergleich. |

## Kill-Kriterien

```text
NO JUSTIFIED KILL CRITERION
Begründung: Der Lauf klassifiziert einen Aufruf. Er misst keine absolute RF-Frequenz.
```
