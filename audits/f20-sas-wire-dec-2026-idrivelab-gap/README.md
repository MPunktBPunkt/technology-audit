# A-2026-186 — F20 SAS Wire (Dec 2026): smartthings merge vs iDriveLab gap

```yaml
id: f20-sas-wire-dec-2026-idrivelab-gap
audit_id: A-2026-186
title: AAIdrive Kit-wire accepted on F20; iDriveLab field gaps documented
project_id: idrivelab
related_projects: [bimmergestalt-idrive-refs, esp32-bt-analyzer]
started: 2026-12-14
ended: 2026-12-15
status: closed
profile: ops-field
environment: field
standard_version: "0.7.2"
technologies:
  - bmw-sas-auth
  - bmw-etch-rpc
  - bmw-bcl
related_audits:
  - bmw-sas-auth-field-crypto-2026-11-21
  - idriveconnectkit-securityaccess-2026-11-19
  - bmw-connected-sas-auth-2026-11-06
  - f20-idfrivelab-post-sas-cds-2026-12
note: >
  Closes AAIdrive-side of C-SAS-008 (2026-12-14) and iDriveLab kit-merge path
  C-SAS-008-B/C (2026-12-15). Post-SAS CDS/RHMI is A-2026-189.
  No PKCS#7 payloads in git; sizes/SHAs/challenge hex from inbox journals only.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Question

On a real F20 (NBT Evo), does the **AAIdrive CarProber** path (smartthings APP 6177 B + OEM merge → 6774 B wire) yield **16-byte SAS challenge** and **512-byte login**, and how do **iDriveLab 0.3.35** attempts on the same trip differ?

## Verdict (short)

| Path | Outcome |
| --- | --- |
| AAIdrive labdbg via **myBMW tunnel :4007** | **ACCEPTED** — challenge `9127a6ea…`, login 512 B, RHMI 176 caps |
| iDriveLab **RFCOMM ch10** | **No SAS** — `missing_sas_app_p7b`, BCL watchdog only |
| iDriveLab **tunnel :4007** without Anmelden | **No auth** — `rhmi_getCapabilities` → `param handle is invalid` |
| iDriveLab **tunnel :4007** + kit merge (15.12.) | **ACCEPTED** — 6774 B, challenge 16 B, `sas_login` **accepted** (C-SAS-008-B/C) |

Operator docs: [iDriveLab field report](https://github.com/MPunktBPunkt/iDriveLab/blob/main/docs/lab-results-20261214-f20-vehicle-aaidrive-idrivelab.md), [SAS developer guide](https://github.com/MPunktBPunkt/iDriveLab/blob/main/docs/SAS-MYBMW-AUTHENTICATION-DEVELOPER-GUIDE.md).

## Update 2026-12-15

**C-SAS-008-B** and **C-SAS-008-C** are **FACT** on F20 myBMW tunnel (`session-20261215-134131` first success, repeats `153319`, `174135`). Operator report: [iDriveLab 046 authenticated](https://github.com/MPunktBPunkt/iDriveLab/blob/main/docs/lab-results/lab-results-20261215-f20-idrivelab-046-authenticated.md).

## What stays OPEN

- **C-SAS-007:** SPKI equality Kit-APP-leaf ≡ B3-APP-leaf for **smartthings** — desk matrix updated; field not re-run.
- Post-auth **CDS/RHMI** (not SAS wire): see **A-2026-189**.