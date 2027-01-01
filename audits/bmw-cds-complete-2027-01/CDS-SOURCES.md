# CDS sources

## Primary documentation

| Repository | URL | Local path | Commit | Relevant files | Claims |
|------------|-----|------------|--------|----------------|--------|
| BMWConnectedAnalysis | https://github.com/BimmerGestalt/BMWConnectedAnalysis | `/home/martin/projects/BMWConnectedAnalysis` | `9e96ac644c75e4949ebecc253e433d028efb4a91` | `docs/cds.md` | Subscription flow, partial ident table, units in Notes |

## Implementation (BimmerGestalt)

| Repository | URL | Local path | Commit | Relevant files | Claims |
|------------|-----|------------|--------|----------------|--------|
| AAIdrive | https://github.com/BimmerGestalt/AAIdrive | `/home/martin/projects/AAIdrive` | `252342d8fed9fea259bf6f11db36367e09064aa7` | `cds/CDSConnection.kt`, `cds/CDSMetrics.kt`, `CDSProperty` usage | Read/subscribe only; Car Information data plane |
| IDriveConnectKit | https://github.com/BimmerGestalt/IDriveConnectKit | `/home/martin/projects/IDriveConnectKit` | desk checkout | `idriveconnectkit-etch/BMWRemoting.etch`, `CDSProperty.kt` | Full Etch CDS API incl. write methods |

## Other public CDS evidence

| Repository | URL | Local path | Commit | Relevant files | Claims |
|------------|-----|------------|--------|----------------|--------|
| Gauge-App-for-NBTEvo-and-EntryNav2 | https://github.com/MGD4096/Gauge-App-for-NBTEvo-and-EntryNav2 | `/home/martin/projects/Gauge-App-for-NBTEvo-and-EntryNav2` | `9e2357759ef872c4cb2ffbdfe1e541e4f84ecdbf` | `docs/EntryNav2/CDS.md`, `src/cds_values.hpp` | F40 CDS names + update rates; gauge mapping |

## MPunktBPunkt lab

| Repository | URL | Local path | Commit | Relevant files | Claims |
|------------|-----|------------|--------|----------------|--------|
| iDriveLab | https://github.com/MPunktBPunkt/iDriveLab | `/home/martin/projects/idrivelab` | `0ab74b0a09921de710c0ce467524206ce7500632` | `docs/examples/cds-property-catalog.json`, `feature-cds/*`, protocol CDS decode | F20 wire 181/264; VALUE 110/264; CarTelemetry |
| iDriveSim | https://github.com/MPunktBPunkt/iDriveSim | `/home/martin/projects/idrivesim` | desk checkout | `fixtures/bmw/f20-hs/cds_property_idents.json`, `EtchSasStub.cs` | 264-ident F20 field catalog; replay |
| technology-audit | https://github.com/MPunktBPunkt/technology-audit | `/home/martin/projects/technology-audit` | (this commit) | `audits/bmw-cds-complete-2027-01/*` | Cross-layer matrix |

## Prior audits (CDS slices)

| Audit | Path | Use |
|-------|------|-----|
| A-2026-189 | [f20-idfrivelab-post-sas-cds-2026-12](../f20-idfrivelab-post-sas-cds-2026-12/README.md) | First F20 authenticated CDS + 31-name probe |
| A-2026-196 | [bmw-connected-analysis-coverage-2026-12](../bmw-connected-analysis-coverage-2026-12/README.md) | BCA + Etch command inventory |
| A-2026-189 C-POST-CDS-004 | claims in A-2026-189 | 167 RESPONSE / 264 sweep |

## Desk wire (write API, non–iDriveLab campaign)

| Source | Path | Claims |
|--------|------|--------|
| bt-analyzer B3 bundle | `/home/martin/projects/bt-analyzer/docs/evidence/FIELD_B3_GATEB_20261121T112446Z/forensic/` | `cds_setPropertyAsync` observed on wire — **not** imported as F20 iDriveLab proof |

## Clone policy

External repositories remain **outside** `technology-audit`; only paths, commits, and evidence summaries are committed here.