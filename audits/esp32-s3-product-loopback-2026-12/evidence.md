# Evidence

| ID | Record | Status |
|----|--------|--------|
| EVID-178-LOOP | Product loopback HTTP runs, esp-iq `959c0bf`, 2026-12-06T22:55Z to 22:58Z | pass |

Firmware was the image already on the boards, esp-iq 0.4.0 from `333e114`. This run did not flash and did not read an image SHA from the device. The host under test is `959c0bfe71da40b3f876ca9b716e9550e2f4d347`.

Devices: `.88` USB `54CE026242` on `/dev/ttyACM0`, `.89` USB `54CE025095` on `/dev/ttyACM1`. The ACM index is only the transport.

Records in the product repo, `docs/evidence/loopback-web/`:

| Direction | Capture | Samples | Fs | CRC | Payload SHA-256 | Peak from the samples |
|---|---|---|---|---|---|---|
| `.89` TX → `.88` RX | `eb569283-fba1-4710-bf27-4fbcf8b048a6` | 16380 | 16000000 | `6ba1d8ba` | `94503e4f4b6144d1cb5baff3dec400aa2007ec6d02a5d111a147cdf53d022c7d` | 998046.875 Hz |
| `.88` TX → `.89` RX | `4d4ffb38-c7ef-44d9-b7a2-62acdd602fd5` | 16380 | 16000000 | `b4a9cf6f` | `80571819e04c9380071df0d2d5d14a30ab3bf57ed8ab716b1caa9ded0e60db8f` | 1000000 Hz |

Both iqcap headers say `center_frequency_hz: UNKNOWN`. The RF label on the CAP16 command was 2412. That label is not a measured carrier.

## Waveform and stop

TX CONFIG channel label 1, 40 MS/s. Load of the host IQ10 tone, 2560 words, amplitude 400 counts, CRC `96d8d611`. Start line: `STARTED n=2560 channel=1 rate_msps=40 nco_clear=forced freq_abs=UNKNOWN power_dbm=UNKNOWN`. Stop line after each finished direction: `STOPPED running=0 radio_owner=tx state=stopped`.

## How the peak was taken

`iqviz.spectrum` on the CAP16 samples, FFT 8192, Hann, resolution 1953.125 Hz. The reported peak is the strongest bin with `|f| >= 200 kHz`. It is not the 1 MHz constant from the tone generator. One direction fell on 998046.875 Hz, one bin below 1 MHz. The other fell on the 1000000 Hz bin. Both are inside the ±50 kHz window used only as a relative check that the tone was present.

The page draws the existing 1024-point spectrum, both sides of baseband, and a decimated IQ scatter of 4095 points from the same capture. Those arrays were in the HTTP response. No browser was opened. The two PNG files in the evidence directory are drawings of the stored spectrum arrays, not screenshots.

On `.88` TX → `.89` RX the next kept points were 640625 Hz at -15.44 relative dB, 1359375 Hz at -16.32, and 859375 Hz at -16.75. On `.89` TX → `.88` RX the exact peak bin is between drawn points; the kept point at 1000000 Hz is -5.96 relative to that peak. Relative dB here is the normalized FFT. It is not dBm and not EIRP.

## Session

The server log opened `/dev/ttyACM1` and then `/dev/ttyACM0` for `.89` TX → `.88` RX, and the opposite order for the other direction. There was no third open before the response. Both ports were closed after TX STOP.

## Rejections

Missing TX, missing RX, TX port equal to RX port, and waveform `file`: HTTP 400, verdict FAIL, no open in the log.

Abort after both opens and before start: verdict FAIL, `error=aborted`, `started=false`, no capture, `STOPPED running=0 radio_owner=hub state=idle`.

A second abort was sent only after a capture had already finished. That direction stayed PASS, and the stop line was `STOPPED running=0 radio_owner=tx state=stopped`. The ports were free afterwards.

A bad CRC and a capture with no tone were not put on the wire. Fixture peaks 0 Hz and 3 MHz, and a missing capture, score FAIL in the host function. Fixture peak 998046.875 Hz scores PASS. That is the classifier, not a second hardware fault.

## Limits on the response

`absolute_rf UNKNOWN`, `power_dbm UNKNOWN`, `eirp UNKNOWN`, `phy NOT_PROVEN`. The spectrum object sent to the page has no absolute peak field.

## Not this record

No new modulation. No sweep. No PLL or AGC change. No firmware change. No change to esp-capability. No browser click. A finished capture is not turned into a failure by a late abort, and a start without a capture is not a pass.
