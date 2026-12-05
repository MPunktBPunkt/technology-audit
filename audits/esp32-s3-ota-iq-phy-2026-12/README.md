# A-2026-167 — limits of the relative OTA IQ path between .89 and .88

```yaml
id: esp32-s3-ota-iq-phy-2026-12
audit_id: A-2026-167
title: QPSK on the .89 to .88 IQ path decides through 1 MSym/s; 16-QAM does not repeat the A-2026-166 error rate
project_id: esp32-esp-iq
started: 2026-12-05
ended: 2026-12-05
status: evidence
profile: lab-tool
environment: lab
standard_version: "0.7.2"
product_repo: ESP32.esp-iq
technologies:
  - esp32-s3-silicon
related_audits:
  - esp32-s3-ota-iq-mod-2026-12
  - esp32-s3-ota-nco-txrx-2026-12
note: >
  A-2026-166 showed a working relative complex OTA IQ path from .89 to .88.
  A-2026-167 measures the limits of that path. Absolute RF frequency and
  absolute TX power stay unknown. A-2026-139 through A-2026-166 were not edited.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Question

How fast, how clean, and how robust is the relative IQ path that A-2026-166 already decoded?

## Evidence

ESP32.esp-capability `docs/evidence/2026-12-05-ota-iq-phy-88-89/`.

## FACT

Rectangular QPSK decides at 50, 100, 250, 500, and 1 MSym/s. The full OFF/ON rule holds through 500 kSym/s. 16-QAM meets that rule at no tested rate. 8-PSK is clean at 50 and 250 kSym/s. RRC α=0.50 decides and α=0.35 does not. Positive commanded tone steps inside the ±40 kHz corrector still decide. 64-QAM was not sent.

## INFERENCE

The bad 8-PSK windows, and the negative tone steps, are misses of the existing M-power search. The 16-QAM symbol errors at 100 kSym/s remain after that search has already sat within 1.5 kHz of 1 MHz.

## UNKNOWN

Absolute TX RF frequency, RX LO, TX power, EIRP, path loss, and SNR.

## Result

The relative path was characterized. It was not turned into a faster modem, and it was not given an absolute frequency.
