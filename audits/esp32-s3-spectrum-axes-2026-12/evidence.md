# Evidence

| ID | Record | Status |
|----|--------|--------|
| EVID-181-AXES | Relative-dB axis, CAP16 mix-down command, USB READ of both banners, 2026-12-07 | pass |

The host is esp-iq `660f6d49ec632a654c296ea87171210a3f7fae86`. Firmware stayed 0.4.0 and was not flashed. esp-capability stayed `ae7d2cb`. The numeric note in the product repo is `docs/evidence/spectrum-axes/REPORT.md`.

## Axis

The canvas labels the Y axis in relative dB of the normalized FFT. The health response on this host reports `command_label_mhz` 2412, `wifi_channel` 1, and `absolute_rf` UNKNOWN. Center 0 on the plot is baseband.

## READ

| USB serial | Banner firmware | Match to 0.4.0 |
|---|---|---|
| `54CE026242` | 0.4.0 | yes |
| `54CE025095` | 0.4.0 | yes |

Each check opened that serial port. Opening the port restarts the board. The list itself does not.

## Not observed here

No browser click on the tick marks. No new CAP16 in this note. No dBm calibration. A-2026-121 through A-2026-180 were not edited.
