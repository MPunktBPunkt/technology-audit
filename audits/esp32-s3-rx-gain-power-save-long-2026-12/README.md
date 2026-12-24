# A-2026-158 — two-second hold of the RX-gain word with power save off

```yaml
id: esp32-s3-rx-gain-power-save-long-2026-12
audit_id: A-2026-158
title: Under WIFI_PS_NONE the forced RX-gain word stays 0x00c052ed for 2 s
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
  - esp32-s3-rx-gain-power-save-2026-12
  - esp32-s3-rx-gain-word-writer-2026-12
note: >
  One associated station, channel 11 held, one window of 2 s.
  No AGC call and no capture. esp_phy_enable was not traced.
  A-2026-139 through A-2026-157 were not edited. .89 was not opened.
  The trigger desk produced no new claim and has no audit id.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Question

Does `0x00c052ed` stay in `0x6001c02c` for at least 2 s after one `phy_force_rx_gain(1, 0)` while the driver power-save mode is `WIFI_PS_NONE`?

## Evidence

ESP32.esp-capability `docs/evidence/2026-12-05-rx-gain-power-save-long/`.

## FACT

On `.88`, image `0.17.3` git `3c5fc48ab58f`, associated to `5c:49:79:d1:8e:a6` on channel 11, the baseline word was `0x364052ed`. After the driver reported mode 0, one `phy_force_rx_gain(1, 0)` left `0x00c052ed` at 20 µs and at every later scheduled read through 2.000001 s. The 5 ms peek stored no change. Association stayed. The command then called `phy_force_rx_gain(0, 54)`. The next read was `0x364052ed`, and the driver mode was 1 again. A following query read the same word. Bits 22:0 stayed `0x4052ed`.

## INFERENCE

No automatic writer of this word was active during these 2 s while power save was off. That extends the 200 ms bound in A-2026-157. It does not identify the function that writes the word back when minimum modem sleep is on.

## UNKNOWN

Whether `esp_phy_enable` ran. Whether a writer appears after 2 s. Whether a pulse shorter than the 5 ms peek was missed. Whether bits 31:24 are a gain index. Whether bit 23 is an AGC bypass.

## REJECTED

A second writer independent of the power-save effect, inside this window. A claim that the held word is a calibrated gain. Gate 15B and Gate 15C as an automatic next step.

## Next gate

Not started. A later order can observe AGC words during a held window. This audit does not authorize that write or a capture.

## Exit-Kriterien

| # | Kriterium | Status |
|---|-----------|--------|
| 1 | The 2 s hold is not reported as a traced call of `esp_phy_enable` | met |
| 2 | The held register state is not reported as a physical gain | met |
