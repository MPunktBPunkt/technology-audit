# A-2026-162 — the 2405 label reads the 2412 word, and the CAP16 bin is not a fixed offset

```yaml
id: esp32-s3-rx-freq-label-2026-12
audit_id: A-2026-162
title: Product PLLPROBE words for six RX labels, and CAP16 peaks that are not a constant baseband offset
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
  - esp32-s3-zigbee-peak-char-2026-12
  - esp32-s3-slzb-cap16-lobe-2026-12
note: >
  Product PLLPROBE and CAP16 on .88, firmware 0.3.4. No offset path, no
  hand-written regi2c, no external frequency counter. A-2026-139 through
  A-2026-161 were not edited.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Question

Does the CAP16 peak move when the product RX label changes, and does that fix the absolute LO or the earlier −7.3 MHz lobe?

## Evidence

ESP32.esp-capability `docs/evidence/2026-12-05-rx-frequency-calibration-88/`.

## FACT

On six successful `PLLPROBE product` reads, labels 2405, 2410, and 2412 all returned word `306666`. Label 2400 returned `301111`. Labels 2417 and 2422 returned `309111` and `30bbbb`, which match the previously recorded truncating formula at those two labels. `301111` matches that formula at 2402, not at 2400. `306666` matches it at 2412, not at 2405 or 2410. Two other probes returned `000000` while `0x67` stayed `0x20`. Nineteen flood windows at label 2405 had no argmax in −8…−6 MHz. A repeated bin at +1.160 MHz under word `306666` and a repeated bin at −3.840 MHz under word `309111` differ by 5.000244 MHz.

## INFERENCE

The digital peak is not a constant −7.3 MHz offset. The 5 MHz step is consistent with mixing that follows the word. It does not measure the LO.

## UNKNOWN

Absolute external frequency. Absolute LO. Whether the quiet −7.922 MHz bin is the earlier lobe.
