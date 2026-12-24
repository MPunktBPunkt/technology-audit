# Method: ESP32 Modem Dump / Raw-I/Q Capture Verification

```yaml
slug: esp32-modem-dump-capture
title: ESP32 Modem Dump / Raw-I/Q Capture Verification
status: draft
tags: [lab-only, radio-rx, sdr, esp-idf, fragile]
```

## Zweck

Unabhängig verifizieren, was ein undokumentierter ESP32 **dump-engine**-Pfad (ESPARGOS/esp-sdr) tatsächlich liefert — ohne Marketing oder News als SoT. Primär für Sheet `esp32-undoc-iq-rx`.

## Voraussetzungen

- Gepinnter Upstream-Commit (Code+Docs)
- Ziel-Chip benannt (G17); zuerst vorhandenes S3-Board
- Epistemic Tags: Upstream-Code-FACT ≠ Lab-MEASURED
- Kein TX im RX-Schwerpunkt (Kategorien A–D trennen)

## Ablauf

1. **Taxonomie** — Dump-Engine ≠ JTAG ≠ Stack-Debug (`DEBUG-TAXONOMY`).
2. **Desk forensics** — `receiver.c`, ring/spectrum/iq-stream, Registertabelle, Buffer-Math.
3. **Reject pass** — Continuous≠full-rate host IQ; Tune-Range≠RF; etc.
4. **Lab PoC** — CAP → SPEC → optional IQS; Repro-Metadatenpflicht.
5. **Negative tests** — out-of-lock, oversized CAP, transport limits.
6. **Optional correlation** — RF energy timing vs known BT/Wi‑Fi event (no full PHY decode).
7. **Feedback** — Evidence-IDs → Application/Sheet; `ta-assist index`.

## Artefakte

- Audit under `audits/esp32-raw-iq-modem-capture-*/`
- `lab/` raw captures + logs
- claims.yaml with transfer_limits

## Pass / Fail

| Kriterium | Pass | Fail |
|-----------|------|------|
| Desk | Register/buffer/mode claims cited to pin+path | Claims only from Heise/README paraphrase |
| Lab CAP/SPEC | CRC-valid frames, 2 runs, metadata complete | Timeout/marker stuck / unreproducible |
| Continuous claim | Documented coverage/decimation | Asserted lossless 80 MS/s USB IQ |

## Fallstricke

- Foreign-desk FACT als Lab verkaufen
- Sheets `esp32-undoc-iq-rx` und `sdr-spectrum-fft` vermischen
- S31 PARLIO-Stream mit SRAM-Dump gleichsetzen
- „Backdoor“-Rhetorik ohne Evidence

## Beispiel-Einsätze

| Audit | Hinweis |
|-------|---------|
| `esp32-raw-iq-modem-capture-2026-11` | Pilot dieser Methode |
