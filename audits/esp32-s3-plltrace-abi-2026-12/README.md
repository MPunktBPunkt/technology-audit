# A-2026-185 — regi2c mask hooks and the channel state they can see

```yaml
id: esp32-s3-plltrace-abi-2026-12
audit_id: A-2026-185
title: repaired regi2c mask traces, and what set_chanfreq still does not show
project_id: esp32-esp-iq
started: 2026-12-08
ended: 2026-12-08
status: evidence
profile: lab-tool
environment: lab
standard_version: "0.7.2"
product_repo: ESP32.esp-iq
technologies:
  - esp32-s3-silicon
related_audits:
  - esp32-s3-tune-trace-2026-12
  - esp32-s3-rx-freq-label-2026-12
  - esp32-s3-rf-offset-rx-2026-12
note: >
  Lab image on USB 54CE025095 only. The four-argument PLLTRACE log stays
  method-limited. No absolute LO, no 5/6 divider, no mixer-injection
  claim. A-2026-121 through A-2026-184 were not edited. esp-capability
  stayed ae7d2cb. .89 was restored to a product image afterwards.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Question

After the regi2c mask hooks forward every argument, what does one `set_chanfreq` actually change, and what still separates labels 2405 and 2410 from 2412 when the 24-bit word matches?

## What this run showed

The repaired hook logs `msb`, `lsb`, `data`, and the original return. A mask write on `0x62:00` matches the following full-byte write. The old 100-poll, 3 ms timeout does not recur.

`set_chanfreq` on an already associated radio logs seven regi2c calls and no capacitor walk. The walk is inside `set_rf_freq_offset`. Its new order is 224 down to 219, then 225 up to 230, then 224. The old order that started at 220 is not this run.

Labels 2405 and 2410 leave the same snapped `0x62`, `0x63`, `0x65`, `0x66`, `0x67`, and the same four MMIO words as 2412, including word `306666`. Their CAP16 windows are louder. The snapped set does not contain the difference. `0x65:00` bit 4 stays 0. `0x66` does not move. No absolute frequency is claimed.

## Phase close

This audit closes the RF research phase. The product image stays FW 0.4.2. esp-capability stays unchanged. Absolute LO, the PLL divider structure, the mixer injection side, the hertz meaning of one VCO-cap step, the unread state behind the 2405/2410 CAP16 difference, the full meaning of `0x6b`, and further analog or PHY state stay open. They are not blockers. The same boundary is recorded in `docs/ESP32-S3-RF-CHAIN-FACTS.md` section 7.
