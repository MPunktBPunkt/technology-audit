# A-2026-174 — the RX command surface is on both S3 boards

```yaml
id: esp32-s3-rx-product-surface-2026-12
audit_id: A-2026-174
title: esp-iq 0.3.9 answers the same RX command contract on .88 and .89
project_id: esp32-esp-iq
started: 2026-12-06
ended: 2026-12-06
status: evidence
profile: lab-tool
environment: lab
standard_version: "0.7.2"
product_repo: ESP32.esp-iq
technologies:
  - esp32-s3-silicon
related_audits:
  - esp32-s3-rx-product-gate-2026-12
  - esp32-s3-trigger-qam-2026-12
note: >
  Product interface check of the image built from esp-iq ce7c225.
  A-2026-121 through A-2026-173 were not edited. No new RF claim.
  Absolute frequency stays UNKNOWN.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Frage

Erreicht die Produkt-Befehlsfläche von esp-iq 0.3.9 den vorhandenen CAP16-Pfad auf `.88` und auf `.89`?

## Drei Ebenen

| Ebene | Ergebnis |
|---|---|
| Capability proven | unverändert in A-2026-121, A-2026-125, A-2026-127, A-2026-172 |
| Product interface implemented | esp-iq `ce7c225`, Firmware 0.3.9 |
| Hardware verification passed | `.88` und `.89`, dasselbe Image, siehe Evidence |

`RX STATUS`, `RX CONFIG`, `RX CAPTURE` und `RX TRIGGER` sind Aliase der bestehenden `IQ`-Befehle. Argumentreihenfolge bleibt `n`, Rate-Code, Kanal-Label. Der Dump-Pfad ist der bisherige.

## Ergebnis

Beide Boards haben den Produktvertrag beantwortet. `PLLPROBE` kommt als `ERR unknown` zurück. Eine Aufnahme mit 16380 Samples, Rate 6 und Label 2412 hatte gültiges CRC. `freq_abs` blieb `UNKNOWN`. Der POWER-Trigger speichert die Host-Software-Default 40 und bewertet nicht auf dem Chip.

## Nicht geändert

A-2026-121 bis A-2026-173. Kein TX. Keine neue Capture-Implementierung.
