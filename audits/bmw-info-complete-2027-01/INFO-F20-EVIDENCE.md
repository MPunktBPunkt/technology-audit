# INFO F20 evidence

**0 of 1** symbols F20-MEASURED.

| Symbol | Grade | Capture / notes |
|--------|-------|-----------------|
| `info_getSystemInfo` | **F20-NOT-CAPTURED** | No `info_getSystemInfo` in iDriveLab `docs/examples/**/f20-field**/*.jsonl` harvest (A-2026-202). No runtime call in iDriveLab product code — decoder listing alone is **not** wire evidence. |

## Search guidance

Mine captures for: `info_getSystemInfo`, `_result_info_getSystemInfo`, `"method":"info_getSystemInfo"`.

## Distinction

| Observation | Grade |
|-------------|-------|
| Kit defines RPC | SOURCE-CODE-FACT |
| BCA CarAPI intents | SOURCE-DOCUMENTATION-FACT (different layer) |
| Hypothesis “works like `ver_getVersion`” | **REJECTED** as F20 evidence |