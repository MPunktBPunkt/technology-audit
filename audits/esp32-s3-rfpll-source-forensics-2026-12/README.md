# A-2026-135 — ESP32-S3 RFPLL source forensics

```yaml
id: esp32-s3-rfpll-source-forensics-2026-12
audit_id: A-2026-135
title: ESP32-S3 FREQ to RFPLL / VCO / CAP source forensics
project_id: esp32-esp-iq
started: 2026-12-03
ended: null
status: evidence
profile: lab-tool
environment: desk
standard_version: "0.7.2"
product_repo: ESP32.esp-iq
technologies:
  - esp32-undoc-iq-rx
related_audits:
  - esp32-s3-rfpll-basics-vco-2026-12
  - esp32-slzb-802154-iq-capture-2026-12
  - esp32-esp-iq-2026-11
  - esp32-iq-capture-2026-11
  - esp32-s3-tx-phy-2026-11
note: >
  Desk source forensics only. No new RAW campaign.
  Extends A-2026-134; does not replace its measurement register.
  Product SoT for CAP16 behavior remains ESP32.esp-iq.
```

Source reconstruction of the path the A-134 register still had open: what `FREQ` does to the ESP32-S3 receive LO, and where that chain stops being visible in source.

Pins and the call chain are in [SOURCE-MATRIX.md](SOURCE-MATRIX.md) and [FREQ-CALLCHAIN.md](FREQ-CALLCHAIN.md). The PLL math, the 5/6 divider, and the VCO scan are in [PLL-VCO.md](PLL-VCO.md). Registers: [REGISTERS.md](REGISTERS.md). Filter: [BANDWIDTH.md](BANDWIDTH.md). Capture aperture: [CAPTURE.md](CAPTURE.md). TX versus RX: [TX-NCO.md](TX-NCO.md). Lab numbers beside the source prediction: [MEASUREMENT-CORRELATION.md](MEASUREMENT-CORRELATION.md). Answers to the fifteen questions: [REPORT.md](REPORT.md).

## Result in one paragraph

`FREQ 2405` on the product does **not** run a visible PLL formula. `esp-iq` calls the closed ROM `set_chanfreq(2405, 0)` and then the dump engine. Upstream `esp-sdr` @ `3ab3b65` does something else for the same number: `set_chanfreq(2412, 0)` plus ROM `set_rf_freq_offset(0, 2405, 0)`, because 2405 is not a Wi-Fi channel. The integer SDM formula `LO = 30 MHz × (32 + W/65536)` is real, and it is implemented in **eSpDR** `lo_plan.h`, not in `esp-sdr` and not in `esp-iq`. The 5/6 CKGEN bit was taken from eSpDR into `esp-sdr` (commit `9cfc5e0fbf`, same day as eSpDR `f279bf8`) and was **not** ported into `esp-iq`. At 2405 MHz that bit is off in both trees. Absolute RF calibration stays UNKNOWN. A successful command does not read a PLL-lock bit on the product.

## Classification

| Topic | Result |
|-------|--------|
| FREQ semantics on esp-iq | FACT: integer MHz label into `set_chanfreq` inside 2400–2484 |
| FREQ→PLL formula in the product | UNKNOWN past the ROM call |
| eSpDR SDM formula | FACT of that planner; not the product writer |
| 5/6 provenance eSpDR → esp-sdr | PROVEN as mechanism, not as a copy of `tune_pll()` |
| 5/6 in esp-iq | NOT PORTED |
| S3 VCO capacitor scan in open code | NOT PRESENT (S2 and eSpDR have one; S3 product does not) |
| CAP16 N=16380 | FACT software cap; bank is 16384 words |
| CAP20 | FACT 10+10 pack; not 20 MS/s; same N |
| NCO ≠ RX dump | FACT; both can still share `set_chanfreq` as the radio LO |
| Absolute RF | UNKNOWN |

Evidence: EVID-S3PLL-ESPSDR, EVID-S3PLL-ESPDR, EVID-S3PLL-PROVENANCE, EVID-S3PLL-ESPIQ, EVID-S3PLL-TXTREE, EVID-S3PLL-ESP32SDR, EVID-S3PLL-MEAS, EVID-S3PLL-PLANNER. Pointers in [evidence.md](evidence.md).

## Exit

| # | Criterion | Status |
|---|-----------|--------|
| 1 | FREQ 2405 call chain written down to a register or an explicit ROM break | met |
| 2 | 5/6 provenance classified from the commit, not from the README alone | met |
| 3 | SDM formula either derived from code or marked UNKNOWN at the break | met |
| 4 | Absolute RF not promoted from the two WLAN anchors | met |

## Open

- Disassembly or a vendor source of S3 `set_chanfreq` / `set_rf_freq_offset` (rounding, reference, capacitor search).
- A live read of BBTOP `0x67:4/5` and RFPLL `0x62:12` after the product's `prepare_rx(2405)`.
- A CW comparison of `set_chanfreq(2405)` versus `set_chanfreq(2412)` + `set_rf_freq_offset(0, 2405, 0)`.
