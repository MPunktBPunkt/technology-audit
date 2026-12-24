# Evidence — f20-sas-wire-dec-2026-idrivelab-gap

Research host paths (not in git). PKCS#7 bodies stay on host only.

| ID | Record | Status |
| --- | --- | --- |
| EVID-F20-14-AA-SAS-150421 | Inbox `~/idrive-lab/inbox/aaidrive-lab-20261214-150421/` | pass |
| EVID-F20-14-IL-150721 | Inbox `~/idrive-lab/inbox/session-20261214-150721/` | pass |
| EVID-F20-14-IL-151452 | Inbox `~/idrive-lab/inbox/session-20261214-151452/` | pass |
| EVID-F20-14-DESK-SMARTTHINGS | `~/idrive-lab/dist/sas-app-smartthings.p7b` (6177 B), extract from AAIdrive labdbg APK | pass |
| EVID-F20-15-IL-134131 | Inbox `~/idrive-lab/inbox/session-20261215-134131/` (0.3.46, first IL SAS success) | pass |
| EVID-F20-15-IL-153319 | Inbox `~/idrive-lab/inbox/session-20261215-153319/` (0.3.48, repeat SAS) | pass |
| EVID-F20-15-IL-174135 | Inbox `~/idrive-lab/inbox/session-20261215-174135/` (0.4.1) | pass |
| EVID-F20-15-AA-134300 | Inbox `~/idrive-lab/inbox/aaidrive-lab-20261215-134300/` (paired AAIdrive) | pass |
| EVID-F20-15-STATUS-134223 | Inbox `~/idrive-lab/inbox/status/status-20261215-134223Z.json` | pass |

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

## EVID-F20-15-IL-134131

**App:** iDriveLab **0.3.46**. **Tunnel:** `127.0.0.1:4007`.

`events.jsonl`: `cert_wire_selection` **REQUIRED_MATCH** / `kit_merge_external_app_p7b`, `challenge_received` hex `10c3a8cd8e359dd0da4f00e94bfa630c`, `_result_sas_login` **accepted**.

Cross-write: [lab-results-20261215-f20-idrivelab-046-authenticated.md](https://github.com/MPunktBPunkt/iDriveLab/blob/main/docs/lab-results/lab-results-20261215-f20-idrivelab-046-authenticated.md).

## EVID-F20-15-IL-153319 / EVID-F20-15-IL-174135

Repeat SAS success **0.3.48** / **0.4.1**; same **6774 B** wire class and distinct per-run challenge bytes. Post-SAS CDS/RHMI: audit **A-2026-189**.

## EVID-F20-15-AA-134300

AAIdrive reference same afternoon: **6774 B** cert, **512 B** login, **176** RHMI capabilities (`vehicle.type=F20`).

## EVID-F20-15-STATUS-134223

`authPhase` **AUTHENTICATED** snapshot for session **134131** drive.