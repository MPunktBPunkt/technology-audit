# Quellenmatrix — A-2026-123

```yaml
audit: esp32-s3-tx-phy-2026-11
updated: 2026-11-29
```

| Quelle | Typ | Primär? | Geprüft (Stand) | Nutzbar für |
|--------|-----|---------|-----------------|-------------|
| jochenhammes/esp32-sdr-trx@`e1aebbf` (main) | Code+Docs | **ja** | ✓ shallow | Polar release TX; TX≠IQ statement |
| jochenhammes/esp32-sdr-trx@`6de35a5` (`research/iq-tx`) | Code+Docs+Author lab | **ja** | ✓ shallow | Playback engine, IQTEST, Phase A/B logs |
| whstudio123/esp32-iq-tx@`cf88cb6` | Code+Docs | **ja** | ✓ shallow | Packaged IQ TX; NCO-disable narrative; S3/S31 |
| lozaning/ESP32SDR@`dbff7bb` | Code+Docs | **ja** | ✓ shallow / prior A-2026-043 | Tone TX + DAC-no-RF Falsifikation |
| mb6611/esp32-d8tx@`d435ae3` | Code+Docs | **ja** | ✓ shallow | 39 kHz tones → 2-FSK; Classic ESP32 |
| Falconier/ESPtransceiver@`44368bb` | Code+Docs | **ja** | ✓ shallow | 28.6 Hz / gain corroboration vs polar |
| ESPARGOS/esp-sdr@`3ab3b65` | Code | RX only | A-2026-121 | Public TX withheld (TX-001) |
| A-2026-121 / A-2026-122 | Own Lab SoT | **ja** | ✓ | `.88` RX CAP/SPEC; BLE vectors |
| Sheets polar / wifi-tone / undoc-iq-rx | KB SoT | **ja** | ✓ | Contract Abgrenzung |
| Heise / Reddit / Blog | Journalism | **nein** | — | Einstieg only |

## Citation rule

Technische Aussage → Repo+Commit+Datei **oder** Lab Evidence-ID.  
Author-Pluto/HackRF-Zahlen aus `IQ-TX-PHASE-A.md` = `INFERENCE`/`INFERRED` bis eigene Remessung = `MEASURED`.

## Desk clones

Lokal unter `desk/` (gitignored). Regenerierbar aus Pins in README YAML.
