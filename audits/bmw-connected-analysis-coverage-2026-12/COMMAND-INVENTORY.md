# COMMAND-INVENTORY

**Machine-readable:** [command-inventory.yaml](command-inventory.yaml) · **generator:** `technology-audit/tools/bmw_connected_analysis_inventory.py`

Etch symbols parsed from **IDriveConnectKit** `BMWRemoting.etch` (68 entries). Each record includes `domain`, `direction`, `parameters_raw`, `source.documentation` (BCA file hits), `f20_status`, `evidence`.

## Domain summary

| Domain | Count | BCA documentation depth |
|--------|------:|-------------------------|
| SAS / security | 5 | Strong (`authentication.md`) |
| CDS | 8 | Good (`cds.md`) |
| AM (Application Manager) | 9 | Medium (`application-manager.md`, `app-behavior.md`) |
| RHMI | 22 | Strong for lifecycle; weak for dispose/getState |
| AV | 10 | Good (`rhmi-audio.md`) |
| MAP | 11 | Good (`rhmi-map.md`) |
| INFO / VER | 2 | Minimal (Kit only) |

## BCL (not Etch)

From `protocol-bcl.md` — **SOURCE-DOCUMENTATION-FACT**:

| Element | Direction | Meaning |
|---------|-----------|---------|
| BCL header (8 bytes) | bidirectional | Command, Dest, Src, Length |
| Command **2**, Dest **0x0FA4** | phone→HU (tunneled) | Etch RPC payload (≤4000 B/data) |

Handshake / knock details: `app-behavior.md` sequence diagrams.

## AIDL (Binder, not Etch)

`ICarSecurityService` — **SOURCE-DOCUMENTATION-FACT** + local AIDL:

| Method | Direction | Notes |
|--------|-----------|-------|
| `createSecurityContext` | app→Connected | packageName validated |
| `releaseSecurityContext` | app→Connected | |
| `loadAppCert` | app→Connected | P7B for `sas_certificate` |
| `signChallenge` | app→Connected | challenge → signed login blob |

MyBMW ≥5.1: service absent — alternative SAS paths (**A-2026-186**, libaudio).

## Doc-only / naming drift

| Name | Issue |
|------|--------|
| `rhmi_triggerHMIEvent` | Used in BCA `speech.md` / list-index section; Kit Etch lists `rhmi_triggerEvent` only — treat as **INFERENCE** same wire until capture proves alias |
| `rhmi_setModel` | `speech.md` only — likely editorial alias for `rhmi_setData` |

## Per-command detail

Full parameter semantics are **only** recorded in YAML where BCA or Kit signature provides them. Open fields (`wire_effect`, `returns`) stay empty rather than invented.

**Examples (abbreviated):**

- `rhmi_setData(handle, modelId, value)` — phone→HU — updates DESCRIPTION model — BCA `rhmi-resources.md` — F20: **MEASURED** (State-24, toolbar); list 570 visibility **UNKNOWN**.
- `rhmi_ackActionEvent(handle, actionId, confirmId, success)` — phone→HU — completes RA action — BCA combinedAction — F20: **PARTIAL** (acks without setData tested).
- `cds_onPropertyChangedEvent` — HU→phone — JSON property payload — BCA `cds.md` — F20: **MEASURED** (vehicle keys, A-2026-189).