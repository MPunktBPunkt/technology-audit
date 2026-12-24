# A-2026-183 — Spectrum trace over CAP16 FFTs

```yaml
id: esp32-s3-spectrum-trace-2026-12
audit_id: A-2026-183
title: the spectrum curve is a normal, average, max-hold, or min-hold trace of CAP16 FFT power
project_id: esp32-esp-iq
started: 2026-12-07
ended: 2026-12-07
status: evidence
profile: lab-tool
environment: lab
standard_version: "0.7.2"
product_repo: ESP32.esp-iq
technologies:
  - esp32-s3-silicon
related_audits:
  - esp32-s3-analysis-views-2026-12
  - esp32-s3-spectrum-axes-2026-12
  - esp32-s3-product-loopback-2026-12
note: >
  Product trace at esp-iq 69eb210 on firmware 0.4.0. Average is the mean
  of linear FFT power, then relative dB. The browser was clicked, including
  a 390 px viewport. The I/Q filter is not implemented. A-2026-121 through
  A-2026-182 were not edited. esp-capability was not changed.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Question

Can the spectrum show Normal, Average, Max Hold, and Min Hold from real CAP16 captures, with the peak on that curve, without mixing a new FFT axis into an old trace and without changing constellation or I/Q?

## What this run showed

Yes. Normal shows the current capture. Average is the arithmetic mean of fftshifted `|FFT|^2`, then `10*log10` relative to that trace. Max hold and min hold keep the binwise max or min of the same linear power. Clear drops the hold. A 16 MS/s trace is not kept after an 80 MS/s capture when the mode stays Normal. View span only crops the drawing.

The peak readout is the visible trace. Constellation and I/Q stay the last capture. Single Average clears the window and takes the selected number of captures. Continuous keeps the existing acquire loop.

Both loopback directions passed on the first attempt.

## What stays unknown

Physical noise power, absolute RF, dBm, and EIRP. PHY stays NOT_PROVEN. The digital I/Q filter is NOT_IMPLEMENTED and is only a later step in the processing order.
