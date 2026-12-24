# Evidence

| ID | Record | Status |
|----|--------|--------|
| EVID-177-WEB | Product HTTP chain of host/analyzer-web, esp-iq `0941caa`, 2026-12-06T21:06Z | pass |

Firmware on the wire was the boot line `ESP-Hub v0.4.0`. This run did not read an image SHA. The earlier image hash in A-2026-176 is not copied here as a live value. The host under test is esp-iq `0941caaa359b18a4c595641fb5ad2f43b5ff0d1f`. The page buttons call these routes. A browser was not clicked. Loopback was not started.

Devices seen by `/api/devices`: `.88` USB `54CE026242`, `.89` USB `54CE025095`. The ACM index is only the transport. `.88` was `/dev/ttyACM0` and `.89` was `/dev/ttyACM1` during this run.

Boot fields kept as printed. `.88`: IP `192.168.178.88`, mDNS `esphub--68B6B329339C.local`. `.89`: IP `192.168.178.89`, mDNS `esphub--68B6B32BC568.local`. MAC field: `not reported by serial status`. Image SHA field: `not reported by the device`. The mDNS string was not split into a MAC.

## .88

First `TX STATUS` opened the port and took 7.95 s: `state=idle radio_owner=hub`. The next `TX STATUS` took 0.03 s and the log did not open the port again. `TX STOP` before playback: `STOPPED running=0 radio_owner=hub state=idle`. `TX CONFIG 1 80`: `ERR bad_rate`. `TX CONFIG 1 40`: `OK channel=1 rate_msps=40 fs_hz=40000000 freq_abs=UNKNOWN power_dbm=UNKNOWN`. `TX START` before load: `ERR load`. Load of the host tone: `LOADED n=2560 crc=96d8d611 format=IQ10`. `TX START` before release: `ERR radio_busy`. Release: `OK radio_owner=released`. Start: `STARTED n=2560 channel=1 rate_msps=40 nco_clear=forced freq_abs=UNKNOWN power_dbm=UNKNOWN`. Status while playing: `state=playing radio_owner=tx running=1`. Stop: `STOPPED running=0 radio_owner=tx state=stopped`.

Close, then CAP16 16380 / rate 6 / label 2412. The open was logged again. Result: n=16380, fs=16000000, label 2412, CRC `e8223dfd`, host BB trust `TRUSTED`, absolute peak knowledge `unknown`. The following `TX STATUS` stayed on that session and read `state=idle radio_owner=hub`, which is the state after that boot. It took 6.12 s. It did not open the port a second time.

## .89

Switching devices logged an open of the other port and took 8.00 s. `TX STATUS` was idle, `radio_owner=hub`. `TX CONFIG 1 40` matched the `.88` OK line. Load of an IQ10 file: `LOADED n=512 crc=2b4d0da3 format=IQ10`. Start before release: `ERR radio_busy`. Release, then `STARTED n=512 channel=1 rate_msps=40 nco_clear=forced`. Status: `state=playing radio_owner=tx`. Stop: `radio_owner=tx state=stopped`.

Close, then the same CAP16 window. id `b92a03b6-899f-428a-9a31-c3ad48896010`, n=16380, fs=16000000, label 2412, CRC `dbf30849`, host BB trust `VISIBLE_NOT_TRUSTED`, absolute peak knowledge `unknown`. That trust word is the existing analyzer label for the baseband peak. It is not an absolute frequency and not a PHY.

Switching back to `.88` opened that port again and took 7.95 s. Status was idle, `radio_owner=hub`.

## Rejections before any open

Missing device: HTTP 400 `no_device`. Tone length 100: `bad_samples`. Amplitude count 800: `amplitude_counts`. A bad file and a word with a bit above the IQ10 field: `format`. Each of these returned in under 0.01 s and did not log an open.

## Evidence view after the run

Device `.88`, USB `54CE026242`, firmware `0.4.0`, the IP and mDNS above, SHA and MAC unreported. The stored capture was the later `.89` window, because the view keeps one capture. Limits: baseband the A-2026-127 ±5 MHz label, absolute RF `UNKNOWN`, power `UNKNOWN`, EIRP `UNKNOWN`, PHY `NOT_PROVEN`. The page text says absolute RF is UNKNOWN, dBm is not a measurement, and the Loopback Run control is disabled.

## Not this record

No two-board loopback. No new tone measurement. No dBm. No image hash read from the device. No browser click.
