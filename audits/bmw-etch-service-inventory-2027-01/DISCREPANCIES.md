# Etch inventory discrepancies

## A — Kit present, BCA silent or partial

| Symbol / area | Kit | BCA | Notes |
|---------------|:---:|:---:|-------|
| `info_getSystemInfo` | ✓ | ✗ | No dedicated BCA page; may appear in `carapi.md` indirectly |
| `am_show*` hints | ✓ | partial | BCA narrative only (spinner), not separate RPC names |
| `cds_setProperty*` | ✓ | ✗ | Write APIs in Etch only |
| `ver_getVersion` | ✓ | partial | Mentioned under protocol, not service page |
| `sas_crl`, `sas_permission` | ✓ | partial | `authentication.md` focuses login flow |

## B — BCA documented, Kit gap

| Item | Status |
|------|--------|
| PIA / VRS / voice enums in Kit | **No** matching `pia_*` / `vrs_*` RPC methods in `BMWRemoting.etch` @ `95492b0` — enums may be legacy or other binding |
| Speech / calendar apps in `known-apps.md` | Behavior docs; RPC may still map to RHMI/AM/CDS |

No BCA page found that documents an Etch method **missing** from local Kit file (single-file `BMWRemoting` service).

## C — AAIdrive uses, BCA thin

| Service | Example | Notes |
|---------|---------|-------|
| AV | `MusicApp`, `AVContextHandler` | BCA `rhmi-audio.md` — transport vs RHMI UI split |
| MAP | `MapApp` | Uses Kit wrappers / RHMI; direct `map_*` Etch calls not found by `.map_*` grep (may use generated client) |

## D — F20 uses method under-audited before

| Symbol | Note |
|--------|------|
| `ver_getVersion` | Present across many F20 captures; not always listed in AM/CDS/RHMI audits |
| `av_playerStateChanged` | Seen in `005/audio` — AV detail audit candidate |
| `rhmi_triggerEvent` | Heavy F20 use (PiDrive / mirror) |

## E — Capture name ≠ Etch definition

| Capture / helper symbol | Kit Etch | Class |
|-------------------------|----------|-------|
| `rhmi_setResourceCached` | **NOT_FOUND** | SOURCE-CODE helper in IDriveConnectKit (`rhmi_setResourceCached`) — **6** F20 log lines |

Treat as **wrapper**, not a ninth service.

## F — Version / signature drift

Local pins used for this audit; if upstream Kit commit changes `rhmi_create` overloads, re-run `build_etch_inventory.py`.

## G — Unknown RPC strings

See [UNKNOWN-ETCH-CALLS.md](UNKNOWN-ETCH-CALLS.md) — currently `rhmi_setResourceCached` only.