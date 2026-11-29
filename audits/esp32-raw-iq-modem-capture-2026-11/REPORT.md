# ESP32 Raw-I/Q / Modem Debug Capture — Technology Audit Report

```yaml
audit: esp32-raw-iq-modem-capture-2026-11
status: interim-after-lab-cap16
updated: 2026-11-29
pin: ESPARGOS/esp-sdr@3ab3b65
```

## 1. Executive Summary

Desk forensics on pin `3ab3b65` confirmed the dump-engine story in code. **Lab 2026-11-29 on ESP32-S3 .88:** **CAP16 3/3** (UART) → **C-IQ-008 FACT.** Host fix CT100 `dev6=/dev/ttyACM1` → **on-chip SPEC 2/2 CRC-valid** (native USB) → **C-IQ-011 FACT.** Continuous ≠ lossless 80 MS/s host IQ remains REJECTED.

## 2. Ausgangslage

Prior KB: Sheet `esp32-undoc-iq-rx` + foreign desk A-2026-031 (upstream doku as FACT). This campaign independently re-verifies and adds Lab path. Heise = non-primary.

## 3. Was ESPARGOS entdeckt hat

Siehe `DEBUG-TAXONOMY.md` + `EVID-IQ-2026-11-29-001..003`. Factory-`adctrig` origin = `HYPOTHESIS` until IDF blob audit.

## 4. Exakte Bedeutung des Debug-/Testpfades

Modem-internal dump block ≠ JTAG ≠ stack debug. Details: `DEBUG-TAXONOMY.md`.

## 5. Hardwarearchitektur

`ARCHITECTURE.md`.

## 6. Registeranalyse

`REGISTERS.md` — S3 primary.

## 7. Memory-/Buffer-Architektur

`BUFFER-SAMPLING.md`.

## 8. I/Q-Datenformat

`IQ-FORMAT.md`.

## 9. Sampling

S3 rates 80/40/16 MS/s in firmware (`FACT` code). Achieved-on-board = Lab pending.

## 10. RF-Tuning

Tune accept 100–6000 MHz ≠ physical RX (`REJECTED` C-IQ-009). PLL lock ~2.4 GHz (+5 GHz C5) per upstream — Lab verify S3.

## 11. Continuous Capture

`CONTINUOUS-AND-FFT.md`.

## 12. Chip-Matrix

`firmware-targets.json` + how-it-works table — Desk FACT as upstream; Lab only S3 first.

## 13. USB/UART/Ethernet-Transport

Protocol in `docs/protocol.md` (pending deep cite pass). S31 Eth/USB stream = later / separate path.

## 14. Reproduzierbarkeit

CAP16: **3/3** on `.88` with metadata under `lab/2026-11-29-s3-88/`. See `LAB-RUN-RESULT.md`.

## 15. Eigene Messungen

CAP16 + I/Q plausibility + host FFT supplemental; on-chip SPEC blocked (host ACM1 node).

## 16. RF ↔ Bluetooth/Wi-Fi-Korrelation

Pending Phase 2.

## 17. Möglichkeiten

RF observation layer under protocol analyzers — contingent on C-IQ-008.

## 18. Grenzen

Snapshot gaps; partial FFT coverage; uncalibrated gain; band-limited RF; no public TX (A).

## 19. Sicherheits-/Architekturbetrachtung

Undocumented; reverse-engineered; multi-generation presence in esp-sdr ports (`FACT` code matrix). „Backdoor“ language **not** used. Secure Boot interaction = `UNKNOWN`.

## 20. TX-Abgrenzung

`TX-SEPARATION.md`.

## 21. Epistemic rollup

| Status | Examples |
|--------|----------|
| FACT | Dump engine programming; S3 addresses; 16380; continuous≠full-rate; IQS decimation; RX-only public FW |
| INFERENCE | Exact silicon ADC topology |
| HYPOTHESIS | Factory `adctrig` purpose |
| UNKNOWN | Our S3 MEASURED; librftest match; correlation; sensitivity |
| REJECTED | JTAG synonym; 100–6000 MHz RX; 80 MS/s lossless USB IQ |

## 22. Offene Fragen

See README + Sheet open_points; plus LIBRF blob; board inventory.

## 23. Recommended Next Experiments

1. Identify ACM/USB board → flash S3 profile @ pin  
2. CAP16 + SPEC happy path → `EVID-IQ-LAB-S3-*`  
3. Negative N1 tune-out-of-lock  
4. Optional IQS  
5. BT advertise correlation sketch  

## 24. Quellen und Repositories

`SOURCE-MATRIX.md`.
