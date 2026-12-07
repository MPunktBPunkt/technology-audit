# A-2026-184 — Wi-Fi channel labels and display smoothing

```yaml
id: esp32-s3-channel-vbw-2026-12
audit_id: A-2026-184
title: the product page tunes Wi-Fi channel labels and smooths only the drawn spectrum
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
  - esp32-s3-spectrum-trace-2026-12
  - esp32-s3-analysis-views-2026-12
  - esp32-s3-wlan-rf-label-2026-12
  - esp32-s3-tx-product-surface-2026-12
note: >
  Product page at esp-iq 48e033f on firmware 0.4.0. Channel labels are
  CH1 through CH13. BLE and Zigbee presets are not offered. VBW smooths
  the drawn trace only. A-2026-121 through A-2026-183 were not edited.
  esp-capability was not changed.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Question

Can the product page select a Wi-Fi channel label, keep that label distinct from absolute RF, reset the spectrum trace on a label change, and smooth only the drawing?

## What this run showed

Yes for CH1 through CH13. The page sends the nominal label, 2412 MHz through 2472 MHz, and refuses any other value. A channel change clears the trace and does not capture until ACQUIRE. The same Average mode did not keep CH11 bins after the next capture used the CH1 label.

TX shows the channel label. The carrier stays UNKNOWN. Playback repeats the loaded IQ10 block until STOP. A single burst is not offered.

VBW Off matches the trace. VBW Medium moves the marked peak and leaves the capture id, CRC, and samples alone. The peak marker is the peak of the curve on screen.

Both loopback directions passed on the first attempt.

## What stays unknown

Absolute RF, the TX carrier, TX power, EIRP, and PHY. BLE and Zigbee frequency presets are NOT_IMPLEMENTED. The I/Q filter is NOT_IMPLEMENTED.
