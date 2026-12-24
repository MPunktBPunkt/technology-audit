# A-2026-172 — host triggers and one synchronized 16-QAM window

```yaml
id: esp32-s3-trigger-qam-2026-12
audit_id: A-2026-172
title: Default CAP16 triggers do not separate a known IQ waveform from the lab floor, and synchronized 16-QAM decides on one of five windows
project_id: esp32-esp-iq
started: 2026-12-06
ended: 2026-12-06
status: evidence
profile: lab-tool
environment: lab
standard_version: "0.7.2"
product_repo: ESP32.esp-iq
technologies:
  - esp32-s3-silicon
related_audits:
  - esp32-s3-rx-detection-threshold-2026-12
  - esp32-s3-ota-iq-phy-2026-12
  - esp32-s3-ota-iq-mod-2026-12
note: >
  A-2026-172 uses the existing .89 IQ TX and .88 CAP16 path. The host
  triggers are scored separately from symbol decisions. 64-QAM was not
  sent. A-2026-139 through A-2026-171 were not edited.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Question

Can the existing host triggers separate a known IQ waveform from the laboratory floor, and how far does a known-training demodulator get on that same path?

## Evidence

ESP32.esp-capability `docs/evidence/2026-12-06-trigger-qam-characterization/`.

## FACT

At the default thresholds, POWER and PEAK detect every full-amplitude ON window and still accept a large share of OFF windows. BAND accepts almost every OFF window. A held-out POWER threshold of 70, a PEAK threshold of 60, and an IQ threshold of 180 each give 9/10 and 0/10 on loud QPSK. QPSK payload decisions are 0 errors on four ON windows. 16-QAM training locks on five ON windows. One of them has payload SER 0/32 and EVM 0.089. The other four do not meet SER 0.02. 64-QAM was not sent.

## INFERENCE

The 16-QAM payload errors in this run follow CAP16 samples sitting on the int8 rails. The training lock and the carrier estimate do not explain them.

## UNKNOWN

Absolute RF frequency, TX power, and whether 64-QAM would decide on a capture that does not hit the int8 rails.

## NOT EXECUTED

64-QAM, 256-QAM, and 1024-QAM on the air. Trigger latency against the TX edge.
