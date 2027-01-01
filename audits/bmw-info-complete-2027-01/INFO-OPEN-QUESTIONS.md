# INFO open questions

## P0

1. **EXP-INFO-SYSTEMINFO** — After authenticated session, call `info_getSystemInfo` with component strings from any future OEM reference or brute small set (`"HU"`, `"BT"`, package name); capture full `_result` map JSON on F20.

## P1

2. Correlate INFO map keys with `ver_getVersion` / BaseCore version keys in AM `am_registerApp` map (if overlapping keys exist).

## P2

3. Compare with legacy Connected Classic discovery if decompiled sources become available — out of scope unless pinned.