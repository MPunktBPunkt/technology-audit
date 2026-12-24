# Evidence

| ID | Record | Status |
|----|--------|--------|
| EVID-185-ABI | Gate `PLLSTATE CHAN 2412` on USB 54CE025095, abi_match=1, 2026-12-08 | pass |
| EVID-185-OFFSET | One `PLLSTATE OFF 2405` capacitor walk after the hook repair | pass |
| EVID-185-CHAN | Channel labels with the radio up, including the 2410 retry | pass |
| EVID-185-DOWN | Commands whose before-state read `0x66:08=c2` and zero `0x62` | limited |

Product commit is esp-iq `0d18db8506c56e5d225ef26d6958bf1ea935e52b`. The lab app bin is SHA-256 `d5fa84671dfc70854d173c3027279f2c44b554ebcdf56a20b211b26b5bb2d56c`. The lab ELF is SHA-256 `49b8366415690ce97d3679da732c1865f8303791debb2ede96742e4a1b1d80a8`. After the run, USB 54CE025095 was flashed with the product image of that source, SHA-256 `56c0cecd903c43b72cc158f98a53e7e34a57e286b39363d233d59bce2c7e0030`. It booted `ESP-Hub v0.4.2` and `IQ HELP` did not list `PLLSTATE` or `PLLTRACE`. USB 54CE026242 was not opened. esp-capability stayed `ae7d2cb`.

The note in the product repo is `docs/evidence/pllstate-abi-2026-12/REPORT.md`. `plltrace.json` from firmware 0.3.8 is the old four-argument log and is not relabeled.

## Gate

`chan-2412-r6`: `abi=2`, `abi_match=1`, pointers `400357f8`, `40035880`, `4003589c`, `400358d8`. Seven `PLLI2C` lines, all stored. `0x62:07` is read once as `0x03`. The following mask read is bit 2 and returns 0. There is no bit-1 poll and no 3 ms loop inside `set_chanfreq`. The call is 275 µs. CAP16 RMS is 12.4 at 16 MS/s.

On `off-2405-r6`, a mask write of `0x62:00` bit 6 with data 1 turns the full byte from `0xa8` into `0xe8`. Clearing that bit restores `0xa8`.

## Offset walk

`set_rf_freq_offset(0, 2405, 0)` lasts 968 µs and logs 94 calls, only blocks `0x62` and `0x63`. Bit 1 of `0x62:07` is polled twice, 31 µs apart, and the second read returns 1. `0x62:01` is then written `e0 df de dd dc db e1 e2 e3 e4 e5 e6 e0`. `0x62:12` is `04` after `db` and `08` after `e6`. The final snap is word `302aaa`, cap `e0`. The walk that started at 220 is not this record.

## Channel labels

Before each command the station had been restored. A usable before-state is word `306666`, `0x66:08=c3`. Labels whose word changes also change `0x6000e0c4`, `0x6000e150`, and `0x6000e170` by `f_label-2400`, except label 2400, which lands on delta 2 and word `301111`. The new cap byte is already the first hooked read of `0x62:05`. No hooked write touches `0x62` or `0x63` during `set_chanfreq`. `0x65:00` stays `63`. `0x66` stays `50,08,6b,c3`. `0x67:04/05` stays `1f` on both hosts.

| Label | Run | Word | RMS at 16 MS/s |
|---|---|---|---|
| 2405 | `chan-2405-r6` | `306666` | 71.8 |
| 2410 | `retry-2410-a1` | `306666` | 97.4 |
| 2412 | `chan-2412-r6`, `retry-2412-a2` | `306666` | 12.4 and 8.6 |
| 2400 | `chan-2400-r6` | `301111` | 90.5 |
| 2437 | `chan-2437-r6` | `313bbb` | 8.5 |
| 2452 | `retry-2452-a2` | `31bbbb` | 7.2 |
| 2457 | `chan-2457-r6` | `31e666` | 4.5 |
| 2467 | `chan-2467-r6` | `323bbb` | 8.3 |
| 2472 | `chan-2472-r6` | `326666` | 15.5 |

2405 repeats at 40 MS/s (RMS 98.1) and 80 MS/s (RMS 71.2). 2412 at those rates stays near RMS 8. The snapped registers and the four MMIO words of 2405 and 2410 match 2412. Block `0x6b` writes match across those three labels. The I/Q variance ratio is not stably near 23. The strongest off-DC energy is broad and near 520 to 540 kHz, not a one-bin line at 445 kHz, −5 MHz, or −7.922 MHz.

`chan-2410-r6`, `chan-2452-r6`, `retry-2452-a1`, and `retry-2412-a1` start with `0x66:08=c2` and zero `0x62`/`0x63`/`0x65`. Their CAP16 is a constant rail. They are not channel results. A later attempt of 2452 and of 2412, after `0x66:08=c3`, is the row above.

Absolute RF, dBm, and EIRP stay UNKNOWN. PHY stays NOT_PROVEN.
