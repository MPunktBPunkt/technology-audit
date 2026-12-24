# Evidence

| ID | Record | Status |
|----|--------|--------|
| EVID-174-88 | ESP32.esp-iq `docs/evidence/rx-product-0.3.9/88.json` at `ce7c225` | pass |
| EVID-174-89 | ESP32.esp-iq `docs/evidence/rx-product-0.3.9/89.json` at `ce7c225` | pass |

Image SHA-256 `b594e90607f0a63d124e09cf694245518dba93e2afb74ddd4ea53186a80ecfee`, 1284064 bytes. Built from esp-iq `ce7c225d1596c4711712c00e62a4bfc000ade3d4` with `ESPHUB_IQ_LAB` left at 0.

`.88` is USB serial `54CE026242`, MAC `68:b6:b3:29:33:9c`, port `/dev/ttyACM0` at flash time. Capture `n=16380`, rate 6, label 2412, CRC `faee819e`, `valid=1`, `us=1029`. Host RMS of that window was 37.820. The host POWER engine at software default 40 returned 0 hits. That count is not a detector specification.

`.89` is USB serial `54CE025095`, MAC `68:b6:b3:2b:c5:68`, port `/dev/ttyACM1` at flash time. The same command sequence returned CRC `dceed11d`, `valid=1`, `us=1029`. Host RMS was 18.722. The same POWER engine returned 0 hits.

Both help lines omit the lab commands. Both status lines say `freq_abs=UNKNOWN`, `trigger_eval=host`, and `hardware_pretrigger=NOT_PROVEN`. The IQTX listen addresses differed (`192.168.178.88` and `192.168.178.89`). That is stored configuration, not a second firmware.
