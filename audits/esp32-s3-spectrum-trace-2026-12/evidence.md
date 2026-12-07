# Evidence

| ID | Record | Status |
|----|--------|--------|
| EVID-183-TRACE | CAP16 trace series on USB 54CE026242, 2026-12-07 | pass |
| EVID-183-BROWSER | Product page trace modes, clear, constellation, and I/Q, 2026-12-07 | pass |
| EVID-183-LOOP | Both loopback directions after the trace change, 2026-12-07 | pass |

The product commit is esp-iq `69eb21053390a34f688bf949fe619a972026c6f4`. Firmware stayed 0.4.0 and was not flashed. esp-capability stayed `ae7d2cb`. The note in the product repo is `docs/evidence/spectrum-trace/REPORT.md`.

## Trace

USB `54CE026242`, firmware 0.4.0. Captures are 16380 samples, FFT 8192 Hann.

Average reached 8/8 on capture `5aecf968-e1bb-4181-954e-e89d992f1463`, CRC `8419448e`. The trace peak stayed −7132812.5 Hz, bin 4540, while that capture peaked at 7199218.75 Hz. Max hold count 3 kept 7199218.75 Hz after a capture peaked at −7921875 Hz. Clear set count 0. The next max-hold capture `b70fdb85-6a2e-4579-af49-199c31e592cf` started at count 1. Min hold count 2 kept −7921875 Hz while that capture peaked at 1160156.25 Hz.

Normal at 80 MS/s, capture `d3dbafb7-efee-4a7e-9f44-4e166144c6b3`, then Normal at 16 MS/s, capture `b58dfa8f-f830-40e3-bb28-5989debdb371`, reported `axis_reset` true and count 1. The relative-dB bin spread was 5.941 on one Normal capture and 4.793 on the finished 8-average. Those are different traces, not a noise-floor measurement.

## Browser

Headless Chromium showed `NORMAL`, `AVERAGE 8 / 8`, `MAX HOLD 3`, and `MIN HOLD 3` on USB `54CE026242`. The peak line was the trace peak. CLEAR TRACE did not acquire. Constellation and I/Q showed capture `29aa119b-3dc9-44e8-90ba-bd42a4464f5e`, CRC `ba67e154`, and said the trace does not change that view. No session close was posted. At 390 px the settings stayed under the plot.

The operator reloaded and confirmed Single Average 4. The button counted `ACQUIRE 1/4` through `ACQUIRE 4/4`. View span 80 MHz only cropped the drawing.

## Loopback

| Direction | Capture | CRC | Peak | Verdict |
|---|---|---|---|---|
| `54CE025095` TX → `54CE026242` RX | `250b4d6d-24c5-474b-bdee-c7ab8cbe5cf7` | `ff8a0975` | 1001953.125 Hz, bin 513 | PASS |
| `54CE026242` TX → `54CE025095` RX | `a1dcc827-a62d-45c7-8137-e4414c4ac648` | `cd3bfcd6` | 1000000.0 Hz, bin 512 | PASS |

Both passing captures are 16380 samples at 16 MS/s with an 8192-bin Hann FFT.

## Not rewritten

A-2026-121 through A-2026-182 were not edited. No dBm, EIRP, or physical noise power was reported as measured. PHY stays NOT_PROVEN. The I/Q filter stays NOT_IMPLEMENTED.
