# Next experiments (A-2026-198)

## P0

### P0-1 MIRROR-FRAME-CAPTURE

Named causal chain (desk): A-2026-199 **[MIRROR-PIPELINE-VERIFY](../idriveconnectaddons-screenmirror-desk-2026-12/OPPORTUNITIES.md)** (F20 **50062** → handle **26** → MediaProjection → **531** IMAGEDATA → Capture → HU A→B→C).

1. Install labdbg **≥252342d** (`nomapNonalyticsFull`).
2. Start **`MIRROR_CAPTURE`** (or research capture with `mirrorPolicy=ALL`) **before** HU navigation.
3. On phone: grant MediaProjection; show **distinct full-screen colors/patterns A → B → C** (timer or slideshow).
4. On HU: operator confirms **visible mirror image** (HUMAN-OBSERVED note with timestamp).
5. Stop capture; verify:
   - CDS **50062** present
   - Handle **26** `setData`/`triggerEvent` journal
   - **`MIRROR_FRAME`** and/or **`BINARY_PAYLOAD`** on handle 26 or mirror model (531 or other)
   - **≥2 distinct sha256** correlated with visible A/B/C windows
6. **Fail interpretation:** if no binary frames but HU visible → conclude **transport outside observed path**, not “mirror broken”.

### P0-2 E22-ACK-TARGET

1. Use iDrive Basic debug RPC `rhmi_ack_action` with explicit **targetModelId** / **targetStateId** (or AAIdrive path if instrumented).
2. Trigger known **actionId** (e.g. 329 scroll) with capture running.
3. Log: `RHMI_ACK_PHASE`, subsequent `setState`, `setData`, CDS context change.
4. Success criteria: correlate **target** fields on wire with **observable** HU navigation (HUMAN-OBSERVED or CDS).

### P0-3 STATE18-570-VERIFY (Basic path)

1. PiDrive Capability Lab mission **RHMI-LIST-570-001** or SETSTATE-VERIFY.
2. `triggerEvent(6)` → state **18** before list **570** `setData`.
3. Compare cell layout to CustomActions reference [IMAGEDATA, empty, text].
4. Capture: iDriveLab session **or** field RFCOMM — **not** labdbg music captures.

## P1

- **VISIBLE-PROPERTY:** sweep property 3 on component tied to list row; journal + HU screenshot.
- **MODEL-515-REMOVE:** register/deregister app; watch 515 rows vs `am_sync`.
- **IC / MultimediaInfo / Statusbar:** dedicated capture when EntIC models 534–537 fire (event 7/8).

## Non-goals

- Do not upgrade `capability-map` from negative capture alone.
- Do not treat Sim 7T mirror tests as F20 proof.