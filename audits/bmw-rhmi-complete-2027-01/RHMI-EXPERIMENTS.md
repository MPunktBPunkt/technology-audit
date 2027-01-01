# RHMI field experiments — six wire gaps

Mini designs for symbols in **F20-NOT-CAPTURED** only. Prioritized by iDriveLab relevance (lifecycle first; remove-handlers last).

## EXP-RHMI-SETSTATE — P0

**Goal:** Emit at least one decoded `rhmi_setState` line in `f20-field` jsonl with known `stateId`.

**Setup:** iDriveLab RHMI lab channel or PiDrive mission (existing `SETSTATE-VERIFY.json` pattern @ idrivelab).

**Steps:** READY session on handle H; call `rhmi_setState(H, 10)` then `(H, 24)`; operator notes HU page; compare to `rhmi_triggerEvent` focus-only A/B.

**Pass:** Wire logger shows method name + handle + state int. **Fail:** HU ignore / SECURITY — still F20-MEASURED for rejection if logged.

## EXP-RHMI-DISPOSE — P0

**Goal:** Capture `rhmi_dispose` after controlled session end.

**Setup:** Open RHMI via AM launch; run minimal UI; exit app from phone.

**Steps:** Instrument ensures dispose runs on teardown (mirror AAIdrive app lifecycle); park / reconnect once.

**Pass:** jsonl `rhmi_dispose` with same handle as create. Informs handle leak hypothesis (OQ-RHMI-002).

## EXP-RHMI-GETSTATE — P0

**Goal:** Pair `rhmi_getState` return with observed HU shell state.

**Steps:** After EXP-RHMI-SETSTATE (or triggerEvent navigation), call `rhmi_getState`; log integer; operator records visible `hmiState` from DESCRIPTION if available.

## EXP-RHMI-CREATE-VERSION — P1

**Goal:** Determine if HU requires `rhmi_create_version` for non-default `RHMIVersion`.

**Steps:** Build minimal APK calling `rhmi_create_version` with documented version tuple; compare to plain create on same vehicle.

## EXP-RHMI-REMOVE-ACTION — P2

**Goal:** Confirm whether remove handlers appear on wire when implementing hot reload.

**Steps:** Register action handler; call `rhmi_removeActionEventHandler` with same triple; grep jsonl. **Rationale:** No current iDriveLab/AAIdrive caller — only if session-reuse feature added.

## EXP-RHMI-REMOVE-HMI — P2

**Goal:** Same for `rhmi_removeHmiEventHandler` after `addHmiEventHandler`.

**Steps:** Register focus handler on known component; remove; observe duplicate-event behavior.