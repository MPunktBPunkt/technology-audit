# Evidence

| ID | Record | Status |
|----|--------|--------|
| EVID-176-OTA | ESP32.esp-iq `docs/evidence/tx-product-0.4.0/ota.json` at `333e114` | pass |

Image SHA-256 `3c9f8ea6035f281767ef16f720f752e60d3355804d7fbdfb914dc3fe0d1b612f`, 1308208 bytes. Built from esp-iq `333e114d7d9f584794210f8050b5f501f0f70735`, firmware 0.4.0, `ESPHUB_IQ_LAB` left at 0. The same input directory was written to both boards and the flash tool verified the hash on each port.

`.88` is USB serial `54CE026242`, port `/dev/ttyACM0` at flash time. `.89` is USB serial `54CE025095`, port `/dev/ttyACM1` at flash time. Those serials are the same pairing as A-2026-174. This run did not read the MAC again.

The host loaded one IQ10 buffer on the transmitter: 2560 words, 40 MS/s, 1 MHz, amplitude 400 inside the words, CRC `96d8d611`. The receiver used the existing CAP16 setting 16380 samples, rate 6, label 2412. A scored window has `valid=1` and a payload CRC match. The pass window for the tone is the strongest bin at least 200 kHz from DC, within 50 kHz of +1 MHz. Absolute hertz and dBm are not scored.

`.88` transmitting, `.89` receiving, 2026-12-06T15:46:02Z. Fresh-boot RX smoke on both boards was CRC-valid before playback. `TX CONFIG 1 80` returned `ERR bad_rate`. `TX CONFIG 1 40` returned `freq_abs=UNKNOWN` and `power_dbm=UNKNOWN`. Start before release returned `ERR radio_busy`. Start then returned `STARTED n=2560 channel=1 rate_msps=40 nco_clear=forced`. Stop returned `running=0 radio_owner=tx`. The scored OFF window was attempt 3, capture id 4, CRC `4e856d14`, peak -7919921.875 Hz, RMS 11.917. The scored ON window was attempt 3, capture id 7, CRC `333f8252`, peak 998046.875 Hz, RMS 91.841. That ON bin is 1953 Hz below +1 MHz. The two earlier windows of each of those captures returned `err=incomplete` with CRC 0. Those are the existing constant-rail CAP16 results and are not spectra.

`.89` transmitting, `.88` receiving, same image and the same command sequence. OFF was attempt 1, capture id 2, CRC `960272b2`, peak 7201171.875 Hz, RMS 9.530. ON was attempt 1, capture id 3, CRC `ce631629`, peak 998046.875 Hz, RMS 91.239. The ON bin is again 1953 Hz below +1 MHz. The OFF bin is not in that window.

Both directions passed that relative check. The IQTX listen address in the boot tail was `192.168.178.88` on the first board opened. That is stored configuration, not a second firmware.
