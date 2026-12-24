# A-2026-182 — One CAP16 feeds the spectrum, constellation, and I/Q views

```yaml
id: esp32-s3-analysis-views-2026-12
audit_id: A-2026-182
title: one CAP16 analysis is shared by the spectrum, constellation, and I/Q views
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
  - esp32-s3-spectrum-axes-2026-12
  - esp32-s3-instrument-ui-2026-12
  - esp32-s3-product-loopback-2026-12
note: >
  Product views at esp-iq 4a0b93f on firmware 0.4.0. One ACQUIRE builds
  one analysis. The browser was clicked, including a 390 px viewport.
  Symbols and the VSA figures are not measured. A-2026-121 through
  A-2026-181 were not edited. esp-capability was not changed.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Question

Does one ACQUIRE feed the spectrum, the constellation, and the I/Q view from the same CAP16, without a new capture when the view changes?

## What this run showed

Yes for the views that are implemented. Spectrum stays the default. Constellation is the I/Q scatter of those samples and names no modulation. I and Q versus sample index use the same samples. I Spectrum and Q Spectrum are FFTs of one component of the same capture. The browser posted two acquires for two ACQUIRE clicks and no acquire for the view changes. A 390 px viewport kept the plot above the settings.

Symbols are NOT_IMPLEMENTED. The result summary lists statuses and no numbers.

The loopback path still runs. The first `.89` to `.88` attempt failed with `ERR incomplete`. The repeat passed, and `.88` to `.89` passed on the first attempt.

## What stays unknown

Absolute RF, dBm, EIRP, and PHY. EVM, MER, phase error, magnitude error, carrier frequency error, I/Q offset, I/Q imbalance, gain imbalance, quadrature error, and power are not measurements of this capture.
