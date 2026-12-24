# A-2026-127 External Repository Forensics

Rule: foreign capability ≠ ESP-IQ FACT.

## Primary — ESPARGOS/esp-sdr@`3ab3b65`

| Field | Value |
|-------|-------|
| Repo | ESPARGOS/esp-sdr |
| Local pin | `work/upstream/esp-sdr` @ `3ab3b65bb62f2d9427ee33c2c3b627427e729294` |
| Relevant code | `main/targets/esp32s3/receiver.c`, `main/common/burst_limits.h`, `main/common/rx_bandwidth.h`, CAP16 packing |
| Capability | Snapshot CAP/CAP16/CAP20, SPEC, IQS decimated stream, LPF/BANDWIDTH |
| Hardware | Multi-chip; S3 native dump @ 80/40/16 MS/s |
| Sampling | Hardware rate bits; docs claim B210 verification of 80/40/16 clocks |
| Capture model | Burst dump to SRAM aperture; not lossless 80 MS/s USB IQ |
| Evidence | Upstream docs + our A-121 lab CAP16 |
| Transfer to ESP-IQ | Adapter reuses dump+pack; FACT only where esp-iq lab reproduced |
| Limits | Undocumented; LPF curves approximate; TX public = RX-only |

## Screened (A-127 relevance only)

| Repository | Used? | Note for A-127 |
|------------|-------|----------------|
| h0m3us3r/eSpDR | desk only | Host viz patterns; no independent S3 BW MEASURED here |
| kingjamez/eSpDRmini | not required | No BW SoT added |
| z2labs/esp-sdr-bridge | prior foreign audit exists | Bridge/transport; not span MEASURED |
| z2labs/sdrpp-esp-sdr-source | not required | Consumer of stream; inherits upstream rates |
| ESPARGOS/SoapyESPSDR | local upstream present | Documents S31-style bandwidth 13–54; **S31 path ≠ S3 CAP16 burst** — do not transfer as .88 FACT |
| djObsidian/wifi-sdr | not used | Out of CAP16 path |

## Transfer limits

- Soapy / S31 streaming bandwidth knobs do **not** automatically apply to esp-iq S3 CAP16 AUTO LPF.
- README sample-rate tables are upstream FACT for those products only until lab-copied.
