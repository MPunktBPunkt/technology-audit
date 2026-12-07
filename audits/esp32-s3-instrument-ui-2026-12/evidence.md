# Evidence

| ID | Record | Status |
|----|--------|--------|
| EVID-180-UI | Instrument page, spectrum acquires, TX start/stop, both loopback directions, 2026-12-07 | pass |

Firmware was the image already on the boards, esp-iq 0.4.0. This run did not flash. esp-capability stayed `ae7d2cb`. The host commit is the one that contains this page. Devices: `.88` USB `54CE026242`, `.89` USB `54CE025095`.

The host is esp-iq `96d87e6d68d63d74ff48ec863a9dd59195932441`. The numeric record in the product repo is `docs/evidence/instrument-ui/REPORT.md`.

## Spectrum

Two acquires on `.88`, 16380 samples, 16 MS/s, 8192-bin Hann FFT.

| Capture | CRC | Peak | Bin |
|---|---|---|---|
| `1dcc99c7-b38a-47a4-9ab8-932b1c7c0884` | `e1aaded2` | -7337890.625 Hz | 4435 |
| `4704ac51-0079-4f81-908a-7cd301caa9d3` | `fe672114` | 1158203.125 Hz | 593 |

No transmitter was running. The peaks differ, and so do the capture ids, so the second call is a new window. The command label was 2412. The series runs from -8000000 Hz to 7998046.875 Hz.

## Generator

`.89`: config, load CRC `96d8d611`, release, `STARTED`, status `running=1 state=playing`, then `STOPPED running=0`. Single burst was not sent.

## Loopback

| Direction | Capture | CRC | Peak | Bin |
|---|---|---|---|---|
| `.89` TX → `.88` RX | `23e227bc-1444-44a0-9c81-2b9804117fed` | `9e83b79c` | 1000000 Hz | 512 |
| `.88` TX → `.89` RX | `273afad4-ec3d-409b-b36b-e7ac227f0ef1` | `ecea4c4d` | 1000000 Hz | 512 |

Both verdicts PASS. Each peak equals the plotted bin.

## Not observed here

No browser. No resized viewport. Those two are NOT_TESTED. No new modulation, no firmware change, no change to esp-capability. A-2026-121 through A-2026-179 were not edited.
