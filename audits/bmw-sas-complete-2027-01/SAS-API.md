# SAS Etch API

Normative signatures: [pinned/BMWRemoting.sas.etch](pinned/BMWRemoting.sas.etch) @ Kit `95492b06`. Matrix: [sas-api-matrix.json](sas-api-matrix.json).

**Events:** none (0 callbacks).

## Registered-app handshake (protocol level)

Etch runs over an established BCL/TCP session (often myBMW localhost proxy on F20 — see [SAS-TRANSPORT-SCOPE.md](SAS-TRANSPORT-SCOPE.md)).

```text
App (registered Connected package)          HU BMWRemoting SAS
─────────────────────────────────────────────────────────────
1. Build public PKCS#7 (APP + connection certs)  [phone-side, OEM merge]
2. sas_certificate(pkcs7_bytes)        ──────►  verify chain / policy
3. ◄───────────────────────────────────────       challenge byte[] (16 B observed F20)
4. signChallenge(challenge)              [OEM Security Module — not an Etch RPC]
5. sas_login(signature_bytes)            ──────►  verify signature
6. ◄ void / _result_sas_login            ─────   AUTHORIZED → rhmi_*/am_*/cds_*
```

| Step | Etch method | Parameter (wire) | Return / async | F20 |
|------|-------------|------------------|----------------|-----|
| 2 | `sas_certificate` | `byte[]` PKCS#7 | `byte[]` challenge | **MEASURED** |
| 5 | `sas_login` | `byte[]` signature (~512 B RSA-4096) | `void`; `_result_sas_login` | **MEASURED** |

Failure modes (observed classes): `SecurityException`, `IllegalArgumentException` on bad PKCS#7 or signature — **no challenge issued** when certificate rejected (A-2026-186).

## Methods (5)

### `sas_certificate`

| Field | Value |
|-------|-------|
| Direction | App→HU |
| Parameters | `byte[] data` — CMS/PKCS#7 bundle (public material) |
| Return | `byte[]` — HU challenge (16 bytes on accepted F20 paths) |
| Throws | `IllegalArgumentException`, `SecurityException` |
| OSS | AAIdrive `MusicApp` / `CarProber`; iDriveLab tunnel SAS |
| F20 | **MEASURED** |

### `sas_crl`

| Field | Value |
|-------|-------|
| Direction | App→HU |
| Parameters | `byte[] data` |
| Return | `void` |
| Throws | `IllegalArgumentException`, `SecurityException` |
| OSS | **No caller** in AAIdrive / iDriveLab product code |
| Partial audits | IDL listed in [connected-sas-auth](../bmw-connected-sas-auth-2026-11-06/AUDIT-REPORT.md) only |
| F20 | **NOT-CAPTURED** (true gap — not “unmeasured happy path”) |

### `sas_permission`

| Field | Value |
|-------|-------|
| Direction | App→HU |
| Parameters | `byte[] data` |
| Return | `string` |
| Throws | `IllegalArgumentException`, `SecurityException` |
| OSS | iDriveLab `Etch.kt` decodes `_result_sas_permission` only — **no TX** |
| F20 | **NOT-CAPTURED** |

### `sas_login`

| Field | Value |
|-------|-------|
| Direction | App→HU |
| Parameters | `byte[] data` — signature response from OEM module |
| Return | `void` |
| Throws | `IllegalArgumentException`, `IllegalStateException`, `SecurityException` |
| Preconditions | Successful `sas_certificate` challenge for same session |
| OSS | All AAIdrive car apps; iDriveLab after OEM sign |
| F20 | **MEASURED** |

### `sas_logout`

| Field | Value |
|-------|-------|
| Direction | App→HU |
| Parameters | `byte[] data` |
| Return | `void` |
| Throws | `IllegalArgumentException`, `SecurityException` |
| OSS | Documented optional on disconnect (iDriveLab dev doc); **no Kotlin caller** in idrivelab/AAIdrive repos |
| F20 | **NOT-CAPTURED** |

## Crypto detail (public / field-closed)

Field-verified **APP_AUTH** digest construction for accepted logins (B3 capture): pad-u32 `0x02000000`, `Digest = MD5(challenge XOR MD5(pad))`, PKCS#1 v1.5 DigestInfo-MD5 — see [field-crypto audit](../bmw-sas-auth-field-crypto-2026-11-21/README.md). That is **verification math** on captured **public** signatures, not a signing guide.