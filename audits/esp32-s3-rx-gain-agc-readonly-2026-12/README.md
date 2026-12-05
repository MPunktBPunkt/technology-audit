# A-2026-159 — the watched AGC words do not follow the forced RX-gain word

```yaml
id: esp32-s3-rx-gain-agc-readonly-2026-12
audit_id: A-2026-159
title: Two held values of 0x6001c02c leave the three AGC words and phy_get_rx_gain unchanged
project_id: esp32-esp-iq
started: 2026-12-05
ended: 2026-12-05
status: evidence
profile: lab-tool
environment: lab
standard_version: "0.7.2"
product_repo: ESP32.esp-capability
technologies:
  - esp32-s3-silicon
related_audits:
  - esp32-s3-rx-gain-power-save-long-2026-12
  - esp32-s3-rx-gain-power-save-2026-12
  - esp32-s3-rx-gain-word-writer-2026-12
note: >
  Two boots, channel 11 held, WIFI_PS_NONE for the two forced windows.
  The AGC enable and disable functions were not called. CSI was not armed.
  No capture. A-2026-139 through A-2026-158 were not edited. .89 was not opened.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Question

While `0x6001c02c` is held at `0x00c052ed` and then at `0x364052ed`, do `0x6001c01c`, `0x6001c034`, `0x6001c080`, or `phy_get_rx_gain(0)` change?

## Evidence

ESP32.esp-capability `docs/evidence/2026-12-05-gate15b-agc-readonly-88/`.

## FACT

On both runs the three words stayed `0xce200ebf`, `0x900187a4`, and `0x4019d408`, and the getter stayed 82, through both 2 s windows and through the restored power-save window. The forced word itself held the commanded value in states A and B. Run 2, after power save was restored and with no further force, one sample at 1.285611 s read `0x324052ed`. The sample 1.259 ms later read `0x364052ed`. The three AGC words and the getter did not change on that sample.

## INFERENCE

In these windows the forced value of `0x6001c02c` does not move the three watched words or the getter. The single `0x32` sample is a separate change of the same word under restored minimum modem sleep. It is not identified with a function.

## UNKNOWN

The meaning of bits 31:24, of bit 23, and of getter value 82. Whether the three words move under a condition this test did not create. Which store produced the one `0x32` sample.

## NOT_PROVEN

An AGC state change, an AGC bypass, a gain index, or a gain in dB. Gate 15C.

## Next gate

Not started. No capture. A later read can watch only `0x6001c02c` under the restored power-save mode, with no force, to see whether `0x324052ed` appears again.

## Exit-Kriterien

| # | Kriterium | Status |
|---|-----------|--------|
| 1 | A constant register is not reported as an AGC bypass or a gain | met |
| 2 | The single `0x32` sample is not assigned to a function | met |
