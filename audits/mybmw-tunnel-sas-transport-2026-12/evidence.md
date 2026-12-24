# Evidence — mybmw-tunnel-sas-transport-2026-12

| ID | Record | Status |
| --- | --- | --- |
| EVID-F20-14-AA-SAS-150421 | AAIdrive inbox journal — all remoting on `127.0.0.1:4007` | pass |
| EVID-F20-14-IL-150721 | iDriveLab RFCOMM — BCL OPEN 4004, no SAS | pass |
| EVID-F20-14-IL-151452 | iDriveLab tunnel 4007 — ping without SAS | pass |
| EVID-IL-CODE-TUNNEL-GUARD | iDriveLab `ConsoleViewModel` vehicle-bmw + `TCP_ETCH` guard | pass |

## EVID-F20-14-AA-SAS-150421

`aaidrive-lab-20261214-150421/remoting-journal.jsonl`: connection host **`127.0.0.1`**, port **4007** on SAS and RHMI RPCs.

No parallel iDriveLab-style RFCOMM capture in AAIdrive journal for that session.

## EVID-F20-14-IL-150721

`session-20261214-150721/events.jsonl`: `RFCOMM_OPEN` ch10, BCL handshake, `OPEN` dest **4004**, watchDog traffic only.

`cert_prepare_failed` / `missing_sas_app_p7b` — application never entered cert wire.

## EVID-F20-14-IL-151452

Peer address `127.0.0.1:4007`, steps `tunnel_preflight`, `tunnel_etch_ping`.

No `challenge_received` / `sas_login` in session summary (partial, 6 events).

## EVID-IL-CODE-TUNNEL-GUARD

Source: [MPunktBPunkt/iDriveLab](https://github.com/MPunktBPunkt/iDriveLab) `app/src/main/kotlin/lab/idrive/console/ConsoleViewModel.kt` (~1285–1305, Dec 2026 main):

- `vehicle-bmw` without `sas-bundle.p7b` requires `sas-app.p7b`.
- `activeLinkEncoding != LinkEncoding.TCP_ETCH` → `cert_field_transport_blocked`.

Documented: `docs/MYBMW-TUNNEL-VS-RFCOMM.md`, `docs/SAS-MYBMW-AUTHENTICATION-DEVELOPER-GUIDE.md` §9.