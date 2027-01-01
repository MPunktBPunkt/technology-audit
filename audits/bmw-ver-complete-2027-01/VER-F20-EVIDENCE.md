# VER F20 evidence

**1 of 1** F20-MEASURED.

| Symbol | Grade | Evidence |
|--------|-------|----------|
| `ver_getVersion` | **F20-MEASURED** | See captures below |

## Observed payload (F20 field)

`VersionInfo(major=5; minor=3; revision=0)` — consistent across:

| Capture / session | Context | Citation |
|-------------------|---------|----------|
| `005` | F20 HU Spotify phase | `captures/005/capture.jsonl` seq 2+ |
| `CAP-20261230-143542` | F20 HU | A-2026-202 inventory |
| `CAP-20261230-143741` | F20 HU | idem |
| `CAP-20261230-161427` | F20 HU | idem |
| `CAP-20261230-161554` | F20 HU | ~5 s keepalive pattern |

## Desk / sim (not F20 field profile)

| Capture | major | Grade |
|---------|------:|-------|
| `CAP-20261230-7T-MIRROR-V3`, `7T-SCREEN-MIRROR-TEST*` | 4 | LAB / sim — see iDriveLab lab-results end-to-end doc |

## Handshake ordering (capture 005)

**F20-MEASURED partial:** First Etch calls are `ver_getVersion` (seq 2, 4) before heavy RHMI/CDS/AV traffic. Session **005** jsonl contains **no** `sas_*` lines — SAS likely established before capture window or via tunnel path not logged in this file.

**UNKNOWN:** Strict global ordering vs `am_registerApp` across all apps — only per-capture partial order is proven.

## Inventory cross-check

[A-2026-202](../bmw-etch-service-inventory-2027-01/etch-api-matrix.json) `ver_getVersion` lists f20Captures including 7T sim names — treat sim separately per table above.