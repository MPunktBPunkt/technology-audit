# Transport scope — SAS Etch vs myBMW tunnel

## In scope (this audit, A-2026-208)

| Layer | What |
|-------|------|
| **Etch RPC** | The five `sas_*` methods on `BMWRemoting` |
| **Payload semantics** | PKCS#7 bytes in, challenge bytes out; signature bytes in, void/`_result` out |
| **Order** | `sas_certificate` before `sas_login`; other `sas_*` only where documented |
| **Use case** | A **registered Connected Drive app** authenticating to the HU (same class as iDriveLab / AAIdrive production flow) |

BCL/USB and TCP port **4004–4008** are **carriers** for Etch; they are not separate SAS APIs.

## Out of scope (linked, not merged)

| Audit | Layer | Why separate |
|-------|-------|----------------|
| [mybmw-tunnel-sas-transport-2026-12 (A-2026-187)](../mybmw-tunnel-sas-transport-2026-12/README.md) | **Product transport**: myBMW holds BT/BCL; third-party apps use `127.0.0.1:400x` localhost proxy | Answers “which socket must work on F20 with myBMW installed?” — not “what parameters does `sas_login` take?” |
| [bmw-bcl / AOA desk sheets](../../technologies/bmw-bcl/SHEET.md) | BCL framing, dest `0x0FA4` | **REJECTED** as SAS semantics (SAS lives inside Etch DATA) |

**Verdict:** A-2026-187 is **verwandt, aber außerhalb des Scopes** of the SAS **API** matrix. This audit references it only for field policy (tunnel before SAS on co-installed F20).

## Not documented here

- Obtaining or cloning another app’s registered identity
- Forging certificates or signatures without OEM module
- Private key extraction

Signing stays on the **phone OEM security module** for the app’s own registered package — described upstream in iDriveLab `docs/DEVELOPER-SAS-MYBMW.md` at protocol level only.