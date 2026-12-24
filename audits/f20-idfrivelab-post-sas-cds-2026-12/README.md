# A-2026-189 — F20 iDriveLab post-SAS: CDS live and HU RHMI shell (Dec 2026)

```yaml
id: f20-idfrivelab-post-sas-cds-2026-12
audit_id: A-2026-189
title: After AUTHENTICATED, which CDS properties and RHMI steps work on F20
project_id: idrivelab
related_projects: [bimmergestalt-idrive-refs]
started: 2026-12-15
ended: 2026-12-15
status: closed
profile: ops-field
environment: field
standard_version: "0.7.2"
technologies:
  - bmw-cds
  - bmw-etch-rpc
  - bmw-rhmi
  - bmw-sas-auth
related_audits:
  - f20-sas-wire-dec-2026-idrivelab-gap
  - mybmw-tunnel-sas-transport-2026-12
  - bmw-rhmi-imagedata-wire-2026-12
note: >
  Scope is behaviour after sas_login accepted on myBMW tunnel :4007.
  Does not re-open SAS wire merge (A-2026-186) or tunnel-vs-RFCOMM (A-2026-187).
  No PKCS#7 or full capabilities maps in git.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Question

Once **iDriveLab** reaches **AUTHENTICATED** on F20 via **kit_merge** + tunnel, what **CDS** data is reliably read, and how far does **AM/RHMI** registration get?

## Update 2026-12-17

- **C-POST-RHMI-005** (FACT): Dec 16 field sessions **075256** / **080626** — lab and minimal DESCRIPTION rejected (`setResource failed.`).
- Desk: iDriveLab [DEVELOPER-RHMI-AAIDRIVE-AUTHORIZATION.md](https://github.com/MPunktBPunkt/iDriveLab/blob/main/docs/DEVELOPER-RHMI-AAIDRIVE-AUTHORIZATION.md) (AAIdrive `carapplications`, digest binding).
- **C-POST-RHMI-002** remains **OPEN** until an authorized `rhmi-authorized/` bundle is field-proven.

## Update 2026-12-17 (field upload)

- **C-POST-CDS-004** (FACT): **0.4.10** session **074424** — **167** RESPONSE via sequential one-shot reads (**264** catalog names).
- **C-POST-RHMI-006** (FACT): **075232** — RHMI tab **`rhmi_blocked`** locally, no `rhmi_create` wire (authorized bundle missing in APK).
- Operator: [lab-results-20261217-f20-idrivelab-0410-cds-rhmi-tab.md](https://github.com/MPunktBPunkt/iDriveLab/blob/main/docs/lab-results/lab-results-20261217-f20-idrivelab-0410-cds-rhmi-tab.md).
- **C-POST-RHMI-007** (FACT): **080345** — RHMI tab **Minimal**, `checkResource` miss, **`setResource failed.`** (W1-B).

## Verdict (short)

| Area | Outcome |
| --- | --- |
| **CDS subscribe** | **FACT** — HU pushes `cds_onPropertyChangedEvent` ~1 s (probe `cdsSubscribeIntervalMs`) |
| **CDS RESPONSE** | **FACT** — four properties with known `ident`: `vehicle.language`, `vehicle.country`, `driving.speedActual`, `sensors.temperatureExterior` |
| **CDS wider probe** | **FACT** — most of 31-name F20 list returns **PLACEHOLDER** (`ident 0` or restricted); JSON may still appear |
| **AM menu** | **FACT** — `am_registerApp` succeeds; **iDriveLab** visible in Connected Drive list |
| **RHMI surface** | **OPEN** (0.4.1 field) — `setResource failed` + `rhmi_initialize` Error **204**; fix staged in iDriveLab **0.4.2** (desk), field re-test pending |
| **rhmi_getCapabilities map** | **OPEN** — auto path often leaves `capabilities.json` empty; AAIdrive reference **176** keys on same tunnel |

Operator summary: [iDriveLab lab-results post-SAS audit](https://github.com/MPunktBPunkt/iDriveLab/blob/main/docs/lab-results/lab-results-20261215-f20-authenticated-audit.md).

## Transfer limits

- One vehicle family (F20 NBT Evo lab car), OnePlus 12 (CPH2581), Dec 2026 firmware.
- CDS counts from session `cds.jsonl` semantics (`RESPONSE` vs `PLACEHOLDER`), not independent HU API documentation.