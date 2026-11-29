# Konflikt: A-121/A-043 DAC-REJECTED vs A-123 Playback-Kandidat

```yaml
audit: esp32-s3-tx-phy-2026-11
rule: Do not delete or silently rewrite prior negative evidence.
```

## A-121 / A-043 (historisch)

| | |
|--|--|
| Pfad | lozaning/ESP32SDR DAC-Replay (Desk `EVID-TONE-2026-10-12-003`) |
| Beobachtung | DAC/Replay konfiguriert / done-artig abgeschlossen |
| RF | **kein** nachgewiesener commanded I/Q-RF-Ausgang |
| KB-Status | Sheet `esp32-wifi-tone-tx`: DAC-Replay auf S3 strahlt I/Q → **REJECTED** |
| Gültigkeit | Bleibt gültig **für diesen Bring-up / diesen dokumentierten Versuch** |

## A-123 (Kandidat)

| | |
|--|--|
| Pfad | `dactrig` @ `0x60033D64` + bank2 + RF keying + **NCO bit18 clear** |
| Quellen | `research/iq-tx`, `esp32-iq-tx` |
| Beobachtung (upstream) | nach NCO-clear: RF-Seitenbänder folgen Samples |
| KB-Status | **CONFLICT / HYPOTHESIS** bis eigenes Lab MEASURED |

## Conclusion (Desk)

```text
The A-121 / A-043 negative result does not by itself reject
the A-123 candidate mechanism.

Different bring-up (especially NCO enable left on) can yield:
  engine done-bit  +  CW/LO only  +  no IQ sidebands
which matches the historical "DAC works, no IQ RF" report
WITHOUT proving the SRAM playback engine is incapable of RF.
```

## Wenn Lab A-123 RF bestätigt

1. `EVID-TONE-2026-10-12-003` **behalten** (historischer Pfad)
2. Neuer `EVID-TX-…` für dactrig+NCO-clear Pfad
3. Sheet-Fallstrick: `SUPERSEDED`/`REVISED` mit Path-Unterscheidung
4. `C-TX-012` entscheiden — **nicht** still überschreiben

## Wenn Lab A-123 RF scheitert (trotz NCO-clear)

1. Prior REJECTED **corroborated** für Lab-`.88`
2. Upstream author results → board/rev/init `UNKNOWN` Transfer
3. `C-TX-005`/`C-TX-007` → REJECTED oder scope-limited
