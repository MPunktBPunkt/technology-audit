# Evidence — f20-idfrivelab-post-sas-cds-2026-12

Research host paths (not in git). No PKCS#7 bodies in git.

| ID | Record | Status |
| --- | --- | --- |
| EVID-F20-15-IL-134131 | Inbox `~/idrive-lab/inbox/session-20261215-134131/` (0.3.46, SAS AUTHENTICATED) | pass |
| EVID-F20-15-IL-153319 | Inbox `~/idrive-lab/inbox/session-20261215-153319/` (0.3.48, long CDS) | pass |
| EVID-F20-15-IL-174135 | Inbox `~/idrive-lab/inbox/session-20261215-174135/` (0.4.1, AM+RHMI) | pass |
| EVID-F20-15-AA-134300 | Inbox `~/idrive-lab/inbox/aaidrive-lab-20261215-134300/` | pass |
| EVID-F20-15-STATUS-153338 | Inbox `~/idrive-lab/inbox/status/status-20261215-153338Z.json` | pass |
| EVID-IL-PROBE-F20 | iDriveLab `docs/examples/probe-f20-lab.json` (31 registers, 4 idents) | pass |
| EVID-F20-16-IL-075256 | Inbox `~/idrive-lab/inbox/session-20261216-075256/` (0.4.4, RHMI reject, hu_menu_blocked) | pass |
| EVID-F20-16-IL-080626 | Inbox `~/idrive-lab/inbox/session-20261216-080626/` (0.4.5, lab+minimal RHMI reject, 179 CDS RESPONSE) | pass |
| EVID-IL-RHMI-AAIDRIVE-ANALYSIS | iDriveLab `docs/DEVELOPER-RHMI-AAIDRIVE-AUTHORIZATION.md` (desk, pins AAIdrive 18a19de) | pass |

## EVID-F20-15-IL-134131

**App:** iDriveLab **0.3.46**. **Tunnel:** `127.0.0.1:4007`. **linkProfile:** `vehicle-bmw`.

SAS (see A-2026-186): `cert_wire_selection` REQUIRED_MATCH, **6774 B**, challenge `10c3a8cd8e359dd0da4f00e94bfa630c`, `_result_sas_login` **accepted**.

`capabilities.json`: placeholder (no decoded capability map in session artifact).

## EVID-F20-15-IL-153319

**App:** **0.3.48**. ~11 min session. SAS chain same wire class (**6774 B**, SHA `b512116d5a65f0fc`).

`cds.jsonl`: **363** `cds_onPropertyChangedEvent` with outcome **RESPONSE**, **2224** **PLACEHOLDER** (counts from semantic outcome field).

RESPONSE JSON examples: `driving.speedActual` 51 km/h class, `sensors.temperatureExterior` 8.0.

## EVID-F20-15-IL-174135

**App:** **0.4.1**. ~58 s after AUTHENTICATED.

`rhmi/events.jsonl`:

- `_result_rhmi_setResource` → HU string **setResource failed.**
- `_result_rhmi_initialize` → **Could not initialize application. Error: 204**
- `am_registerApp` + `_result_am_registerApp` present (menu registration).

`cds.jsonl`: **12** RESPONSE vs **130** PLACEHOLDER in short window.

## EVID-F20-15-AA-134300

Paired AAIdrive labdbg run ~15:42 UTC same tunnel day.

`remoting-journal.jsonl`: **176** capability keys after SAS; `vehicle.type` **F20**.

## EVID-F20-15-STATUS-153338

`link.authPhase`: **AUTHENTICATED**. `registerSummary` (**31** rows): **4** RESPONSE, **25** PLACEHOLDER, **2** UNKNOWN.

RESPONSE names: `vehicle.language`, `vehicle.country`, `driving.speedActual`, `sensors.temperatureExterior`.

## EVID-IL-PROBE-F20

Git: `iDriveLab/docs/examples/probe-f20-lab.json` — explicit `registerIdents` only for the four RESPONSE properties above.

## EVID-F20-16-IL-075256

**App:** **0.4.4**. SAS AUTHENTICATED. `rhmi_setResource` DESCRIPTION → **`setResource failed.`** Tap path: `LAB_DIAG` **`hu_menu_blocked`** (`lab_rhmi_not_ready`).

Repo mirror: `iDriveLab/docs/examples/reference-sessions/session-20261216-075256/`.

## EVID-F20-16-IL-080626

**App:** **0.4.5**. **264** CDS subscribe, **179** RESPONSE outcomes. RHMI: Lab DESCRIPTION then **`rhmi_description_fallback`** minimal DESCRIPTION — **both** `setResource failed.` No `rhmi_initialize` success.

Repo mirror: `iDriveLab/docs/examples/reference-sessions/session-20261216-080626/`. Operator narrative: `iDriveLab/docs/lab-results/lab-results-20261216-f20-idrivelab-044-hu-menu-cds.md`.

## EVID-IL-RHMI-AAIDRIVE-ANALYSIS

Desk analysis of public AAIdrive/IDriveConnectKit sources: RHMI resource slots (`carapplications/`), `rhmi_setResourceCached`, MD5 cache vs SHA-256 cert digests, and iDriveLab `rhmi-authorized/` policy. No PKCS#7 in git.

Git: `iDriveLab/docs/DEVELOPER-RHMI-AAIDRIVE-AUTHORIZATION.md`.