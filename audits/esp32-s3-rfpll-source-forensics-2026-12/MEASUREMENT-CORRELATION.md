# Measurement correlation

A-134 numbers are used as already classified. This file does not refit them. Source predictions are attached only after the call chain in [FREQ-CALLCHAIN.md](FREQ-CALLCHAIN.md).

The product path for a Wi-Fi-grid `FREQ` is `set_chanfreq(mhz, 0)`. That is also the esp-sdr path when `FOFS` is 0. The eSpDR `W` column is what `esp32s3_plan_lo` would emit **if** that planner were the writer. It was not, on these captures.

| Request | Product call | eSpDR planner LO − request | A-134 measurement | Delta worth stating |
|---------|--------------|----------------------------|-------------------|---------------------|
| 2437 (Fritz WLAN CH6) | `set_chanfreq(2437, 0)` | +122 Hz | LO 2437, external RF label 2437, BB ≈ 0. FACT of Phase 2j / 2F. | Planner step is 458 Hz. The reported BB is "≈ 0" on an OFDM lobe, not a CW centroid to 100 Hz. No contradiction and no calibration. |
| 2462 (Fritz / WLAN CH11) | `set_chanfreq(2462, 0)` | −31 Hz | LO 2462, `IQ WIFICH` chan 11 mhz 2462, BB centroid ≈ −0.06…−0.15 MHz, OBW90 ≈ 13–19 MHz. FACT of Phase 2F. | −100 kHz is ~40 ppm of 2462 MHz, and it is the centroid of a 13–19 MHz-wide WLAN spectrum. It is not an SDM residual (−31 Hz). Do not solve `a*FREQ+b` from this pair. |
| 2405 (Zigbee CH11 label) | `set_chanfreq(2405, 0)` which esp-sdr would **not** do | +153 Hz on the planner only | No external CW locked to 2405 in the cited register. The −540 kHz line is a fixed-BB artifact. | The product call and the upstream off-grid call differ. A future CW test has to name which call it used. |
| `.89` controlled CW | TX lab: `set_chanfreq` / channel tone + NCO clear, not the RX dump | not an RX `W` | Used as an in-band stimulus. A-134 REJECTED it as an absolute RF anchor. | Source agrees: see [TX-NCO.md](TX-NCO.md). |

## Two-point affine

Phase 2F already recorded a local `a≈1, b≈0` from the 2437 and 2462 anchors and marked it PARTIAL and local. Both points are Wi-Fi channels on `set_chanfreq`, both show energy near BB 0, and both are wide OFDM signals. That supports "grid label and RF label agree at the level of a WLAN channel" (already FACT). It does **not** measure the 458 Hz planner quantum, the crystal, or the off-grid ROM `set_rf_freq_offset` path.

No new fit is made here.

## What would actually test the formula

A CW whose RF frequency is known independently, captured twice:

1. Product: `set_chanfreq(2405, 0)`.
2. esp-sdr S3: `set_chanfreq(2412, 0)` then `set_rf_freq_offset(0, 2405, 0)`.

Plus a read of `0x63:3/4/5` and `0x62:12` after each. Until those exist, the planner table stays a property of eSpDR.
