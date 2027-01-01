# SAS field experiments — three IDL-only symbols

Prioritized by whether iDriveLab might call them (logout highest among the three).

## EXP-SAS-LOGOUT — P0

**Goal:** One F20 jsonl line with `sas_logout` after successful `sas_login` on tunnel session.

**Setup:** iDriveLab authenticated session; intentional graceful teardown (not kill -9).

**Steps:** Logout RPC with empty or documented payload; observe `_result_sas_logout`; reconnect SAS from cold.

**Pass:** Method string captured. **Fail:** HU ignore — still documents behavior.

**Rationale:** iDriveLab docs mention optional logout; code has **no caller** yet (OQ-SAS-001).

## EXP-SAS-PERMISSION — P1

**Goal:** Discover minimal TX payload and string response.

**Setup:** Post-login authorized session; single guarded call from lab debug channel.

**Steps:** Try empty `byte[]` then small structured blob from BCA hints (if any); log string return or exception class.

**Rationale:** Kit-only today; decode symbols exist in `Etch.kt`.

## EXP-SAS-CRL — P2

**Goal:** Confirm whether HU accepts CRL update RPC during session.

**Setup:** Same as permission — only if OEM/BCA documents CRL bytes (public CRL only).

**Steps:** One `sas_crl` with public CRL bytes if available from wire capture CMS — **never** private material.

**Rationale:** No OSS caller; lowest product priority.