# Phase-1 TX-Method-Matrix (Code / Desk — closed forensics)

```yaml
audit: esp32-s3-tx-phy-2026-11
phase: 1
updated: 2026-11-29
detail: PHASE1-FORENSICS.md
```

| Projekt | Chip | TX-Methode | Sample/Control | RF-Ausgang (upstream) | Arbitrary I/Q | Continuous | Evidence |
|---------|------|------------|----------------|----------------------|---------------|------------|----------|
| esp32-sdr-trx **main** | S3 | Polar PHY | freq+gain records | author 13 cm | nein | ja (polar) | EVID-POLAR-* |
| esp32-sdr-trx **research/iq-tx** | S3 | **dactrig** PLAY | bank2 IQ10; IQ_OP_* | author sidebands after NCO clear | ja (code) | burst + MCU re-trigger; refill FAIL | EVID-TX-*-DACREG/SEQ/STREAMFAIL |
| whstudio123/esp32-iq-tx | S3 (+S31) | **same family** dactrig | preload IQ10; start_loop | claimed RF | ja (preload) | HW loop claimed (bit19); not host stream | EVID-TX-*-IQTX-SAME / BIT19 |
| lozaning/ESP32SDR | S3 | tone + DAC attempt | tone API / DAC | tone yes; DAC **no IQ RF** | attempted | n/a | EVID-TONE-2026-10-12-003 |
| mb6611/esp32-d8tx | **Classic** | 39 kHz tones → 2-FSK | tone offsets | author D8 | nein | keyed | EVID-TX-*-D8CHIP |
| Falconier/ESPtransceiver | S3 | polar-class | 28.6 Hz + gain | author | nein | records | EVID-TX-*-28P6 |
| ESPARGOS esp-sdr public | multi | — | — | TX withheld | — | — | TX-001 |
| Classic APLL FM | Classic | APLL clock FM | audio | UKW | nein | ja | TX-007 |

## Phase-1 checklist

- [x] `radio.c` IQTEST: key → grant → fill → play sequence  
- [x] Streaming E1/E2 fail modes documented  
- [x] esp32-iq-tx vs sdr-trx register parity (+ bit19 CONFLICT)  
- [x] ESP32SDR vs dactrig bring-up distinction (`A121-CONFLICT.md`)  
- [x] d8tx Classic-only  
- [x] ESPtransceiver polar corroboration (desk)  

## Desk-Entscheidung

> Raw-I/Q-Playback ist ein **separater SRAM→dactrig-Contract**, nicht Polar/Tone.  
> RF-Nutzung ist **candidate (author)** und braucht Lab; Continuous-new-IQ ist Desk-**REJECTED**.
