# Unknown Etch calls (F20 corpus)

Scan: `iDriveLab/docs/examples/**/f20-field**/*.jsonl` for `"method"` / `"name"` fields not matching Kit `BMWRemoting.etch` symbols (excluding `_result_*`).

| Symbol | F20 lines | Likely explanation | Status |
|--------|----------:|--------------------|--------|
| `rhmi_setResourceCached` | 6 | IDriveConnectKit Kotlin/Java helper wrapping `rhmi_setResource` + hash check | **RESOLVED** — not Etch |

No additional orphan `service_method` tokens found in the F20-field JSONL harvest at audit time.

**Limits:** Harvest does not parse raw hex Etch frames without decoded method names. Sessions starting mid-flight may omit lifecycle RPCs (**F20-NOT-CAPTURED**, not unsupported).