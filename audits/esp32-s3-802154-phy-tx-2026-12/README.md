# A-2026-170 — a computed 802.15.4 ACK on the IQ TX

```yaml
id: esp32-s3-802154-phy-tx-2026-12
audit_id: A-2026-170
title: The IQ TX emits a computed 802.15.4 ACK sequence, and the SLZB-06 returns no frame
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
  - esp32-s3-real-rf-phy-fingerprint-2026-12
  - esp32-s3-ota-iq-phy-2026-12
  - esp32-s3-zigbee-peak-char-2026-12
note: >
  A-2026-170 asks whether the .89 IQ TX can radiate one defined 2450 MHz
  802.15.4 PHY waveform that the SLZB-06 accepts. The digital ACK sequence
  matches the script's checks. CAP16 shows a narrow line, not a 2 Mchip/s
  lobe. The SLZB-06 returned no MAC frame. A-2026-139 through A-2026-169
  were not edited.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Question

Can the existing `.89` IQ TX produce one IEEE 802.15.4 O-QPSK waveform that an independent SLZB-06 receives with a correct FCS and the expected PSDU?

## Evidence

ESP32.esp-capability `docs/evidence/2026-12-06-802154-phy-tx-slzb06/`.

## FACT

The program built one ACK PPDU, `00000000a70502007e412f`, 704 chips, 14336 IQ10 words, peaks 400 and 400, SHA-256 `9534abacb30058ab1af73b72af8519990970caa0c56351c5158940fbd2e28871`. A 9-byte PSDU does not fit the 16128-word loader. On the air, four valid CAP16 windows at label 2427 show a line a few kilohertz wide near +436 kHz, or at +241 kHz when the IQ peak is 20. The chip-sequence correlation beats the reversed sequence by 3.19, 1.68, 3.16, and 2.85. The FREQ 2425 window peaks at +5.065 MHz with ratio 1.16. The SLZB Inter-PAN set and clear returned success, the NIB stayed on channel 11, and the host log has no MAC data indication.

## INFERENCE

The repeated narrow line is tied to the TX being on. Its width is not the O-QPSK chip-rate lobe, so the capture does not show that the radiated signal is the full computed waveform.

## UNKNOWN

The SLZB-06 did not establish detection, FCS acceptance, or return of PSDU `02007e412f`. Absolute RF frequency and power were not measured.
