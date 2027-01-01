# AM F20 experiments

No production changes to Basic/Lab registration without explicit experimental branch.

## EXP-AM-LIFECYCLE

**Goal:** Full sequence from transport open.

**Procedure:** Start capture at tunnel connect → `sas_login` → `am_create` → `am_addAppEventHandler` → `am_registerApp` → (idle) → user opens tile → `am_onAppEvent` → `rhmi_create` → `rhmi_initialize`.

**Success:** Single timeline JSONL with all methods ordered.

## EXP-AM-MENU

**Goal:** Link AM register to menu visibility + CDS context.

**Procedure:** After register, subscribe `hmi.graphicalContext`; photograph HU; export capture.

**Correlate:** `appId`, map key 1 (title), CDS `menuTitle`, `visibleContext`.

## EXP-AM-EVENT

**Goal:** Classify `am_onAppEvent` for `lab.idrive.basic`.

**Procedure:** Open/close Basic from Connected menu repeatedly; capture all AM + RHMI events.

## EXP-AM-SECOND-ENTRY

**Goal:** Test `AmAppSpec.BASIC` + `BASIC_MIRROR` concurrently.

**Procedure:** Enable Vollbild profile client while menu client active; observe HU tile count and `_result_am_registerApp` errors.

**Risk:** Menu clutter / duplicate identity — use lab APK only.

## EXP-AM-MULTI-SESSION

**Goal:** Two AM handles + two RHMI handles (e.g. Basic + experimental profile).

**Procedure:** Only on bench with disconnect fallback; document handle table.

## EXP-AM-SCREEN-MIRROR-ROLE

**Goal:** Isolate AM vs RHMI in Addons path.

**Procedure:** Capture from addon bind through mirror open; tag first `am_onAppEvent` vs first JPEG `setData`.