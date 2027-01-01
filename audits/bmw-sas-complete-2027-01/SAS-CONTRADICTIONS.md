# SAS cross-audit contradictions

Between [bmw-connected-sas-auth-2026-11-06](../bmw-connected-sas-auth-2026-11-06/README.md) (desk) and [bmw-sas-auth-field-crypto-2026-11-21](../bmw-sas-auth-field-crypto-2026-11-21/README.md) (B3 field). [A-2026-186](../f20-sas-wire-dec-2026-idrivelab-gap/README.md) adds F20 product-path sizing without contradicting Etch method set.

| Aussage | Quelle A | Quelle B | Primärevidenz | Bewertung | Korrektur |
| --- | --- | --- | --- | --- | --- |
| MyBMW **required** for **all** SAS understanding | Desk planning / SecurityService narrative | Field B3: crypto formula wire-closed on capture alone | B3 README C-SAS-002 vs AUDIT-REPORT §7 | **SCOPE SPLIT** | **Signing** needs OEM module for product apps; **verify math** on public sigs does not need MyBMW replay |
| APP_AUTH pad = X509 serial `0x0AA9` | Early informal | Field 18/18: pad-u32 **`0x02000000`** | `SAS_CRYPTO_VERIFY.json` | **REJECTED (A)** | Use field pad in all normative crypto text |
| BCL OPEN on RFCOMM ⇒ SAS possible | Pre-tunnel research habit | A-2026-187: no `sas_certificate` without working prep | mybmw-tunnel evidence | **REJECTED** | OPEN ≠ authenticated Etch ([SAS-TRANSPORT-SCOPE.md](SAS-TRANSPORT-SCOPE.md)) |
| Only `sas_certificate` + `sas_login` exist | Informal summaries | Etch IDL: **5** methods | Kit L132–136 | **SUPERSEDED** | Inventory + this matrix list **crl/permission/logout** as IDL-true, F20-absent |
| Desk lab-verify vs Field 18/18 | Different transports | Same digest formula | field-crypto Lessons | **kein Widerspruch** | Gate A desk + Gate B field consistent |
| Lab-stub cert → F20 ACCEPT | Hypothesis | `SAS_EVAL.md` CERTIFICATE_REJECTED | field-crypto | **REJECTED** | HU policy rejects wrong bundle — expected |

Closed items in altaudits (e.g. closure RSA-VERIFY OPEN superseded by B3) are **referenced**, not re-opened.