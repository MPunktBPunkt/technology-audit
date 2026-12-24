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
| EVID-F20-17-IL-074424 | Inbox `~/idrive-lab/inbox/session-20261217-074424/` (0.4.10, CDS one-shot 167 RESPONSE) | pass |
| EVID-F20-17-IL-075232 | Inbox `~/idrive-lab/inbox/session-20261217-075232/` (0.4.10, RHMI tab rhmi_blocked ×4) | pass |
| EVID-F20-17-IL-080345 | Inbox `~/idrive-lab/inbox/session-20261217-080345/` (0.4.10, LAB_MINIMAL check miss + setResource failed) | pass |
| EVID-F20-17-STATUS | Inbox `~/idrive-lab/inbox/status/status-20261217-075{230,246,418}Z.json` | pass |
| EVID-IL-LAB-17 | iDriveLab `docs/lab-results/lab-results-20261217-f20-idrivelab-0410-cds-rhmi-tab.md` | pass |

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

## EVID-F20-17-IL-074424

**App:** **0.4.10**. **07:44–07:49 UTC**. SAS accepted (**6774 B**, `b512116d5a65f0fc`).

`LAB_DIAG`: `cds_probe_sequential_start` with **264** properties (`staggerMs=150`, `waitMs=2500`).

`cds.jsonl`: **167** `cds_onPropertyChangedEvent` with semantic outcome **RESPONSE** (167 distinct property names). No `rhmi_*` wire; `rhmi/events.jsonl` empty.

Operator narrative: `iDriveLab/docs/lab-results/lab-results-20261217-f20-idrivelab-0410-cds-rhmi-tab.md`.

## EVID-F20-17-IL-075232

**App:** **0.4.10**. Short session after SAS: **4×** `LAB_DIAG` `rhmi_blocked` (`Ressourcen oder Statusbild ungültig`). No Etch RHMI methods in `events.jsonl`.

## EVID-F20-17-IL-080345

**App:** **0.4.10**. RHMI tab **LAB_MINIMAL** (`rhmi_experiment_bundle`: **930 B**, sha256 `b7224f4f962565b9143eeed19cd56183bad7fb5f212fb717dcbd91536bf6c5a0`).

Wire (`rhmi/events.jsonl`): `rhmi_create` → handle **21**; `rhmi_checkResource` then `rhmi_setResource` → **`setResource failed.`** `LAB_DIAG`: `rhmi_check_result` `cached=false`.

Follow-up `rhmi_create` attempts: HU text **RHMI application was already connected** (no second bootstrap without reconnect).

## EVID-F20-17-STATUS

Three app-status uploads during/after the runs; **075418Z** `liveTail` includes the four `rhmi_blocked` lines. `registerSummary` mostly **UNKNOWN** during CDS (UI not refreshed); session `cds.jsonl` is authoritative for CDS counts.

## EVID-IL-LAB-17

Git operator report summarizing CDS one-shot vs 16.12 subscribe and RHMI-tab local block.