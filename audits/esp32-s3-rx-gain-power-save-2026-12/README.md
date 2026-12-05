# A-2026-157 — power-save correlation of the RX-gain word

```yaml
id: esp32-s3-rx-gain-power-save-2026-12
audit_id: A-2026-157
title: Under WIFI_PS_MIN_MODEM the full RX-gain word returns; under WIFI_PS_NONE the forced word holds for 200 ms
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
  - esp32-s3-rx-gain-word-writer-2026-12
  - esp32-s3-rx-gain-force-bit-2026-12
note: >
  One associated station, channel 11 held. Two windows in each power-save
  mode. No AGC call and no capture. esp_phy_enable was not traced.
  A-2026-139 through A-2026-156 were not edited. .89 was not opened.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Question

Does the return of `0x6001c02c` after `phy_force_rx_gain(1, 0)` follow the Wi-Fi power-save mode?

## Evidence

ESP32.esp-capability `docs/evidence/2026-12-05-rx-gain-power-save/`.

## FACT

On `.88`, image `0.17.2` git `d2de20f01c71`, associated to `5c:49:79:d1:8e:a6` on channel 11, both `WIFI_PS_MIN_MODEM` windows wrote `0x00c052ed` immediately and then read the whole pre-test word `0x364052ed` again, one by 20 ms and one by 10 ms. Both `WIFI_PS_NONE` windows still read `0x00c052ed` at 200 ms. The following `phy_force_rx_gain(0, 0)` left `0x004052ed` at once, and that word was still there at 200 ms. Bits 22:0 stayed `0x4052ed`. Association stayed. The AGC functions were not called.

## INFERENCE

The automatic full-word return is bounded to a path that runs while minimum modem sleep is enabled and does not run, within 200 ms, while power save is off. That matches the PHY backup restore named in A-2026-156. The return is not a fixed 40–60 ms timer. These two modem-sleep trials came back inside 20 ms.

## UNKNOWN

The concrete function that stored the word during the window. Whether that function is `esp_phy_enable`. Whether bits 31:24 are a gain index. Whether bit 23 is an AGC bypass. Whether the held `0x00c052ed` survives longer than 200 ms.

## REJECTED

Power save as an explanation that is insufficient. The forced word did not return while power save was off. A claim that `esp_phy_enable` itself wrote the register. Gate 15B and Gate 15C as the next step.

## Next gate

No AGC and no CAP16. The smallest later check is the same force under `WIFI_PS_NONE`, read for longer than one DTIM, still with no capture.

## Exit-Kriterien

| # | Kriterium | Status |
|---|-----------|--------|
| 1 | The correlation is not reported as a traced call of `esp_phy_enable` | met |
| 2 | The held register state is not reported as a physical gain | met |
