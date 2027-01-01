# A-2026-187 — myBMW localhost tunnel vs RFCOMM for SAS (Dec 2026)

> **Verwandt, außerhalb SAS-Etch-API-Scope:** Transport-/Produktpfad, nicht die fünf `sas_*`-Methoden. Domänen-Einstieg: [A-2026-208](../bmw-sas-complete-2027-01/SAS-TRANSPORT-SCOPE.md).

```yaml
id: mybmw-tunnel-sas-transport-2026-12
audit_id: A-2026-187
title: Productive F20 SAS runs on TCP 4004-4008; RFCOMM-open ≠ SAS session
project_id: idrivelab
related_projects: [bimmergestalt-idrive-refs]
started: 2026-12-14
ended: 2026-12-14
status: closed
profile: ops-field
environment: field
standard_version: "0.7.2"
technologies:
  - bmw-sas-auth
  - bmw-etch-rpc
  - bmw-bcl
related_audits:
  - f20-sas-wire-dec-2026-idrivelab-gap
  - nbt-evo-bt-control-plane-closure-2026-11-21
note: >
  Epistemic audit: separates myBMW proxy path from direct RFCOMM research path.
  Does not re-open BCL state machine closure from Nov 2026.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Question

For **F20 field work**, must third-party apps use **myBMW's localhost Etch proxy**, and what mistakes look like "link up" without SAS?

## Verdict

1. **AAIdrive** completed SAS only on **`127.0.0.1:4007`** (same drive as HU BT held by myBMW).
2. **iDriveLab RFCOMM** reached **BCL OPEN 4004** but **never** `sas_certificate` when prep failed — socket is not auth.
3. **Tunnel Etch ping** (`rhmi_getCapabilities` before login) is a **liveness** check only; **`param handle is invalid`** is consistent with **no SAS**.

Desk policy (iDriveLab 0.3.35+): `vehicle-bmw` blocks RFCOMM SAS when kit path mandatory — see iDriveLab `ConsoleViewModel` / [MYBMW-TUNNEL-VS-RFCOMM.md](https://github.com/MPunktBPunkt/iDriveLab/blob/main/docs/MYBMW-TUNNEL-VS-RFCOMM.md).

## Transfer limits

iDriveSim and desk RFCOMM may still accept `oem_getCertificates` (3252 B) — **not** contradicted here; scope is **F20 + myBMW co-installed**.