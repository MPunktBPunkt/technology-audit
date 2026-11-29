# Phase 2 — Firmware provenance

```yaml
audit: esp32-raw-iq-modem-capture-2026-11
phase: 2
```

## Decision: CI artifact @ pin (not local IDF build)

Lab host has ~5 GB free — full ESP-IDF pin checkout not feasible this run.  
Instead: **official GitHub Actions artifact** for the exact audit pin.

| Field | Value |
|-------|-------|
| Repo | `ESPARGOS/esp-sdr` |
| Commit (required) | `3ab3b65bb62f2d9427ee33c2c3b627427e729294` |
| Artifact | `firmware-esp32s3` id `14277028114` |
| Workflow head_sha | **same as pin** |
| Artifact zip SHA-256 | `a981fc6a7c6a8829e77c75a691664a81a86ce33e4540a0bd603aae79ae2509a5` |
| `build-info.json` | profile `esp32s3`, version=pin, `idf_commit` `25fe69f946311abdaf9ad56591f25fedbc20ac98` |
| Local changes | **none** |

Bin SHA-256 (from `manifest.json` / local verify):

| Part | SHA-256 |
|------|---------|
| bootloader | `d1e25c5cdf8c729ca4f805d6f222c29942489d1410c4ee8676c22a40f3352c02` |
| partition | `7f00b6c042a89b15b0cac534f82ed988caf29278ff5700b0c511eb1b5bb7c820` |
| `2-esp_sdr.bin` | `08547fcc2d81366db2d649b37fade7de32a3c64be25cd0c3e73ba45f93cde78b` |

**Epistemic:** Artifact binary ≡ local rebuild of pin is `INFERENCE` (CI provenance); content match to pin is `FACT` via `build-info`/`VERSION?` after flash.
