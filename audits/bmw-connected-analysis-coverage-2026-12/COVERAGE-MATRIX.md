# COVERAGE-MATRIX

BMWConnectedAnalysis topic → existing technology-audit → evidence gap.

| BCA / protocol item | Audit(s) | Strongest evidence | Missing |
|---------------------|----------|-------------------|---------|
| SAS P7B / login | A-2026-186, A-2026-119 | MEASURED wire / libaudio | Third-party appId matrix |
| myBMW tunnel | A-2026-187 | MEASURED | — |
| BCL / Etch framing | bmw-bcl-*, bmw-etch-rpc-* | MEASURED / desk | — |
| RHMI upload / READY | A-2026-190, A-2026-191 | MEASURED F20 | — |
| RHMI combinedAction | A-2026-194 | SOURCE-DOC | F20 setData+ACK chain |
| RHMI events / EntIC | A-2026-195 | SOURCE-DOC + DESCRIPTION | F20 IC missions |
| IMAGEDATA wire | A-2026-188, A-2026-197 | MEASURED cover 456; mirror wire UNKNOWN | MIRROR_CAPTURE A→B |
| CDS subscribe | A-2026-189 | MEASURED | Full key matrix |
| AV transport | A-2026-192 | SOURCE-CODE closed | Dual-plane capture |
| AV context selection | A-2026-193, A-2026-197 | SOURCE-CODE + Spotify AV grant F20 | A2DP correlate; YT/Audible windows |
| Map API | — | SOURCE-DOC only | All `map_*` on F20 |
| Known Apps digests | A-2026-190, IMAGEDB | DESK | Automated SAS↔app map |
| Screen mirror / stream | A-2026-188, A-2026-197 | HUMAN-OBSERVED HUD; addon Nov wire | Frame transport BINARY_PAYLOAD |
| Speech / TTS | — | SOURCE-DOC | — |
| CarAPI provider | — | SOURCE-DOC | — |

## Audit ID quick index (BMW Connected, Dec 2026)

| ID | Directory |
|----|-----------|
| A-2026-186 | `f20-sas-wire-dec-2026-idrivelab-gap` |
| A-2026-187 | `mybmw-tunnel-sas-transport-2026-12` |
| A-2026-188 | `bmw-rhmi-imagedata-wire-2026-12` |
| A-2026-189 | `f20-idfrivelab-post-sas-cds-2026-12` |
| A-2026-190 | `bmw-rhmi-resource-package-differential-2026-12` |
| A-2026-191 | `bmw-rhmi-id5-post-ready-f20-2026-12` |
| A-2026-192 | `aaidrive-audio-transport-forensics-2026-12` |
| A-2026-193 | `aaidrive-audio-source-av-context-2026-12` |
| A-2026-194 | `bmw-rhmi-connected-analysis-desk-2026-12` |
| A-2026-195 | `bmw-rhmi-id5-events-entic-desk-2026-12` |
| **A-2026-196** | **`bmw-connected-analysis-coverage-2026-12`** (this) |