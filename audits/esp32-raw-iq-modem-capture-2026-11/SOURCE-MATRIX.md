# Quellenmatrix

```yaml
audit: esp32-raw-iq-modem-capture-2026-11
updated: 2026-11-29
```

| Quelle | Typ | Primär? | Geprüft (Stand) | Nutzbar für |
|--------|-----|---------|-----------------|-------------|
| ESPARGOS/esp-sdr@3ab3b65 | Code+Docs | **ja** | ✓ Desk Phase 0 | Capture, Register, FFT, IQS, Matrix |
| docs/how-it-works.md | Upstream docs | **ja** | ✓ | Dump-engine narrative |
| docs/spectrum.md | Upstream docs | **ja** | ✓ | SPEC / continuous |
| docs/iq-stream.md | Upstream docs | **ja** | ✓ | S3 IQS |
| firmware-targets.json | Code | **ja** | ✓ | Build targets |
| ESPARGOS/esp-web-sdr | Code | ja (UI/host) | pending | Viewer protocol consumer |
| ESPARGOS/SoapyESPSDR | Code | ja (S31 host) | pending | S31 stream — later |
| espargos.net/espsdr | Site | sekundär-primär | pending re-snapshot | Flasher/UX; not register SoT |
| h0m3us3r/eSpDR | Code | ja (80 MS/s+FPGA) | pending | High-rate bound / contrast |
| Twotoz/C5VRX | Code | ja (C5 app) | prior foreign A-2026-028 | 5 GHz app — not S3 PoC |
| Heise news | Journalism | **nein** | ✓ listed | Einstieg only — `EVID-IQ-2026-11-29-HEISE` |
| OERadio summary | Blog | **nein** | optional | no SoT |
| A-2026-031 foreign desk | Prior KB | secondary | ✓ | Contrast only; not MEASURED |
| ESP-IDF `librftest.a` | Vendor blob | **ja** (for origin) | **not yet** | `EVID-IQ-2026-11-29-LIBRF` |

## Citation rule

Jede technische Aussage im REPORT braucht: Repo + Commit + Datei (+ Funktion/Zeile wenn Code) **oder** Lab Evidence-ID. Heise/Blog allein → unzulässig.
