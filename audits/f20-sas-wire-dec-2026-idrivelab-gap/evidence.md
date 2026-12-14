# Evidence — f20-sas-wire-dec-2026-idrivelab-gap

Research host paths (not in git). PKCS#7 bodies stay on host only.

| ID | Record | Status |
| --- | --- | --- |
| EVID-F20-14-AA-SAS-150421 | Inbox `~/idrive-lab/inbox/aaidrive-lab-20261214-150421/` | pass |
| EVID-F20-14-IL-150721 | Inbox `~/idrive-lab/inbox/session-20261214-150721/` | pass |
| EVID-F20-14-IL-151452 | Inbox `~/idrive-lab/inbox/session-20261214-151452/` | pass |
| EVID-F20-14-DESK-SMARTTHINGS | `~/idrive-lab/dist/sas-app-smartthings.p7b` (6177 B), extract from AAIdrive labdbg APK | pass |

## EVID-F20-14-AA-SAS-150421

**Vehicle:** BMW 38304 `D4:36:39:CF:E1:B5`. **Phone:** OnePlus 12. **Tunnel:** `127.0.0.1:4007`.

From `sas-wire/sas-wire-journal.jsonl`:

| ts (UTC) | type | detail |
| --- | --- | --- |
| 15:03:08Z | bundle | `appRaw_bmw` **6177** B |
| 15:03:08Z | bundle | `mergedWire_bmw` **6774** B |
| 15:03:09Z | challenge | len **16**, ok **true**, hex `9127a6eafe7f515fdce863f11a8962f2` |
| 15:03:09Z | (remoting) | `sas_login` responseBytes **512** |

From `remoting-journal.jsonl`: `sas_certificate` certBytes **6774** → `sas_login` responseBytes **512**.

**Downstream:** `rhmi_getCapabilities` → **176** keys (`vehicle.type=F20`, `hmi.type=BMW ID6L`, 800×480).

Cross-write: [iDriveLab lab-results-20261214-f20-vehicle-aaidrive-idrivelab.md](https://github.com/MPunktBPunkt/iDriveLab/blob/main/docs/lab-results-20261214-f20-vehicle-aaidrive-idrivelab.md) §1.

## EVID-F20-14-IL-150721

**Transport:** RFCOMM channel **10**. BCL through `OPEN` port **4004**; thereafter watchdog only.

`events.jsonl` seq 28: `SAS_AUTH` / `cert_prepare_failed` / `missing_sas_app_p7b` @ 15:07:32Z.

~31 s session, **530 B** `packets.bin` — no Etch SAS payload.

## EVID-F20-14-IL-151452

**Transport:** myBMW tunnel **4007**. **116 B** capture, 6 events.

Tunnel preflight + `tunnel_etch_ping` / `rhmi_getCapabilities` without documented `sas_certificate` on this session.

HU semantic: **`param handle is invalid`** (expected without SAS on fresh Etch handle).

## EVID-F20-14-DESK-SMARTTHINGS

`scripts/prepare-sas-app-smartthings.sh` → `sas-app-smartthings.p7b` **6177 B** from  
`assets/carapplications/smartthings/smartthings.p7b` in `AAIdrive-labdbg-debug.apk`.

Matches inbox `appRaw_bmw` byte count on F20 drive (CN smartthings APP class per openssl subject in deploy docs).