# A-2026-171 — the 802.15.4 waveform matches the table, and label 2425 does not

```yaml
id: esp32-s3-802154-phy-debug-2026-12
audit_id: A-2026-171
title: The computed ACK matches Table 21, and a 2 MHz label step does not move it by 2 MHz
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
  - esp32-s3-802154-phy-tx-2026-12
  - esp32-s3-real-rf-phy-fingerprint-2026-12
note: >
  A-2026-171 compares the A-2026-170 generator with an independent
  Table 21 reading and with one new air placement. The bytes match.
  The SLZB-06 was not asked to listen, because the waveform was not
  at baseband on the 2425 label. A-2026-139 through A-2026-170 were
  not edited.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Question

Which layer of the computed 802.15.4 ACK disagrees with the reference, the IQ path, or the receiver label?

## Evidence

ESP32.esp-capability `docs/evidence/2026-12-06-802154-phy-debug/`.

## FACT

The independent chip table, the published FCS example, and the IQ10 bytes agree with the A-2026-170 generator. A fresh asymmetric probe on channel 4 prefers that sequence over swap, inversion, and reversal. At RX label 2425 the unshifted channel-4 ACK has 68% of its power in the +5 MHz band and 0.2% at baseband.

## INFERENCE

The chip sequence is in that +5 MHz lobe. A programmed difference of 2 MHz between labels 2427 and 2425 is not a 2 MHz baseband step for this transmission.

## UNKNOWN

The SLZB-06 did not establish frame detection. Absolute frequency and power were not measured.

## REJECTED

I/Q swap, sign inversion, and time reversal as the cause of the missing SLZB frame. The description of the A-2026-170 ON windows as only a few-kilohertz tone.

## NEXT

One channel-4 tone captured at label 2425, then one ACK shifted by that measured offset, and an SLZB listen only if that window is at baseband.
