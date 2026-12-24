# A-2026-137 — ESP32 system / firmware inventory

```yaml
id: esp32-system-inventory-2026-12
audit_id: A-2026-137
title: ESP32 system, firmware, and component inventory
project_id: esp32-esp-iq
started: 2026-12-04
ended: null
status: evidence
profile: lab-tool
environment: lab
standard_version: "0.7.2"
product_repo: ESP32.esp-iq
technologies:
  - esp32-s3-silicon
  - esp32-undoc-iq-rx
related_audits:
  - esp32-s3-rfpll-source-forensics-2026-12
  - esp32-s3-rfpll-basics-vco-2026-12
  - esp32-raw-iq-modem-capture-2026-11
  - esp32-s3-hw-limits-2026
note: >
  Read-only lab inventory of the ESP boards reachable on 2026-12-04.
  Serial reads reset the chips into the ROM download mode and hard-reset
  them afterwards. No flash erase, no flash write, no eFuse program, no NVS
  byte read. Does not replace A-2026-135 or A-2026-136.
```

Fingerprint of the ESP32-class boards that were actually on the bench, of the firmware images in flash, and of the Arduino-ESP32 3.3.11 / ESP-IDF v5.5.5 tree those images identify. Fields that were not read stay UNKNOWN.

Machine-readable record: [inventory.json](inventory.json). Narrative: [REPORT.md](REPORT.md). Claim graph: [claims.yaml](claims.yaml). Pointers: [evidence.md](evidence.md). Re-run tool: [`tools/esp32-inventory`](../../tools/esp32-inventory/README.md).

## Ziel

Produce a reproducible FACT / INFERENCE / UNKNOWN inventory of hardware, firmware, toolchain, ESP-IDF, FreeRTOS, components, partitions, and the RF/PHY boundary. Do not promote an SDK library or a datasheet block into a controllable RF API.

## Scope

- Im Scope: USB serial bridges present on the host; HTTP status on the lab LAN for boards that answered; read-only esptool identity, security flags, partition table, bootloader header, and app image identity; local `iq.0.3.x` bins; the installed Arduino-ESP32 3.3.11 prebuilt SDK; the separate `lab/nco_iq_tx_idf` sdkconfig as a source artifact.
- Nicht im Scope: flashing, erasing, eFuse burns, NVS dumps, RF-register experiments, new captures, changes to A-2026-135/136 claims.

## Exit-Kriterien

| # | Kriterium | Status |
|---|-----------|--------|
| 1 | Each serial port that enumerated is either identified or left UNKNOWN with the esptool/sysfs evidence | met |
| 2 | S3 application images are identified by validation hash against repo binaries, not by filename | met |
| 3 | NVS was not read; flash was not written; eFuses were not programmed | met |
| 4 | Missing runtime fields (tasks, CPU Hz, temperature, PHY blob version, kernel git) stay UNKNOWN | met |
| 5 | A-2026-135 and A-2026-136 are cited, not overwritten | met |
| 6 | `tools/esp32-inventory` can repeat the read-only collection | met |

## Decision Trace

| Entscheidung | Benötigte Frage | Evidence-ID | Konsequenz | Wissenszeitpunkt (opt.) |
|--------------|-----------------|-------------|------------|-------------------------|
| Read flash metadata, do not write | Can the fingerprint be taken without changing firmware? | `EVID-INV-POLICY` | Yes. esptool read-flash and get-security-info only. NVS skipped. | KNOWN BEFORE TEST |

## Engineering Review Checks

No product firmware was modified.

| Evidence-ID | Review Check | Wissenszeitpunkt (opt.) |
|-------------|--------------|-------------------------|
| `EVID-INV-POLICY` | The tool allowlist has no write-flash, erase, or eFuse command. | KNOWN BEFORE TEST |
| `EVID-INV-RF` | This audit does not add a claim that an RF PLL register is directly controllable. | KNOWN BEFORE TEST |

## Kill-Kriterien

```text
NO JUSTIFIED KILL CRITERION
Begründung: The campaign records what was readable. It does not test a new RF hypothesis.
A-2026-135 C-S3PLL-004 and C-S3PLL-014 stay UNKNOWN. This audit does not retest them.
```

## Genutzte Methoden

| Method | Pfad |
|--------|------|
| Hardware path gate | [`methods/hw-path-gate.md`](../../methods/hw-path-gate.md) |

## Bezug Inventar

- `esp32-s3-silicon` — chip, package, PSRAM, and USB facts below are lab measurements for these boards.
- `esp32-undoc-iq-rx` — the IQ pin string in the running firmware is recorded. The RF/PHY control boundary is unchanged from A-2026-135/136.

## Ergebnisse

- [REPORT.md](REPORT.md)
- [inventory.json](inventory.json)

## Knowledge Feedback

| Lab/Field | Neue Evidence-ID | Zurück in |
|-----------|------------------|-----------|
| lab, 2026-12-04 | `EVID-INV-HTTP-88`, `EVID-INV-ACM0`, `EVID-INV-ACM1`, `EVID-INV-USB0`, `EVID-INV-HTTP-87` | not copied into the technology sheet; board identity is lab-specific |

Desk-Evidence ≠ Lab-Fact ≠ Field-Fact.
