# Evidence

| ID | Record | Status |
|----|--------|--------|
| EVID-150-HOLDS | `docs/evidence/2026-12-04-gate-rf-adc-phy-path-88/raw/unicast-holds.json` and `csi-forensics.md` in ESP32.esp-capability. Image `0.13.0` git `fbb3afaddb96`, size 1343648, SHA-256 `faff7847eb5ec7012d95727bf12c2510a20c4a13106f66868c7653f76c74c958` | FACT |
| EVID-150-BCAST | `raw/broadcast-holds.json` in the same directory. Image git `018606b9f287`, size 1343296, SHA-256 `649c51a1301b2fb5d11f410b1b26494c11c93e587c84831c3084ee1218eee2ac` | FACT |
| EVID-150-HEADERS | `idf-source-inventory.md`. Headers from Arduino-ESP32 3.3.11, `ESP_IDF_VERSION` 5.5.5 | FACT |
| EVID-150-SYMBOLS | `libphy-findings.md`. `nm` and a size-limited disassembly of `get_iq_value` and `phy_get_adc_rand`. Functions not called | FACT for the two-byte store and the RTC register touch |

`.88` was restored to esp-iq `0.3.4`, sketchUsed 1286064, MAC `68B6B329339C`, phase `5-remote-iqtx`. `.89` was restored to esp-iq `0.3.8`, sketchUsed 1294304, MAC `68B6B32BC568`, name HuProbe. No register was written.
