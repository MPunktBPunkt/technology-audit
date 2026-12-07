# Evidence

| ID | Record | Status |
|----|--------|--------|
| EVID-184-TUNE | CAP16 at CH1, CH6, and CH11 labels, USB 54CE026242, 2026-12-07 | pass |
| EVID-184-BROWSER | Channel change, VBW, constellation, and the generator page, 2026-12-07 | pass |
| EVID-184-TX | TX channel label, rejected channel 37, and IQ10 playback, USB 54CE025095 | pass |
| EVID-184-LOOP | Both loopback directions after the channel change, 2026-12-07 | pass |

The product commit is esp-iq `48e033f8cedd20d305e66211dd1eeaf7a74d0fa6`. Firmware stayed 0.4.0 and was not flashed. esp-capability stayed `ae7d2cb`. The note in the product repo is `docs/evidence/channel-vbw/REPORT.md`.

## Tune

A request for 2402 MHz returned HTTP 400 `channel`. It was not stored as 2412.

| Label | Capture | CRC | Result |
|---|---|---|---|
| CH1, 2412 | `4459babb-ae5a-4f88-888a-467e487c4f89` | `d76e9f79` | PASS, peak 1158203.125 Hz |
| CH6, 2437 | `aec59446-3d31-4729-9492-2d5a405ad5a1` | `82b91ebe` | PASS, axis reset |
| CH11, 2462, first | none | none | `ERR incomplete` |
| CH11, 2462, repeat | `459e2aa5-2393-4728-810f-36967dcb29a6` | `6aef4073` | PASS |
| CH1 after that CH11 average | `20884e82-88d0-4a05-9767-99672e1a524e` | `99b17995` | axis reset, count 1 |
| CH11 Normal | `0797710b-eb03-48bf-9e0b-298c02cccb02` | `7e724d7a` | axis reset from CH1 |

All passing captures are 16380 samples at 16 MS/s. Absolute RF stays UNKNOWN.

## Browser and VBW

Selecting CH6 cleared the trace and did not acquire. The line read `Wi-Fi CH6 · 2437 MHz label. Absolute RF UNKNOWN`. Capture `40164f34-e5ab-45dc-a7ce-9adccb25e605`, CRC `ed61da2c`, then showed VBW Off at −5968750 Hz, bin 5136. VBW Medium marked 1937500 Hz, bin 992, on the same capture, with no new acquire. Constellation and I/Q kept that capture. The generator page showed `RF carrier UNKNOWN` and `Single burst is NOT IMPLEMENTED`.

VBW is a moving average of displayed relative-dB bins: Off 1, Low 3, Medium 7, High 15. It is not an I/Q filter and not an RF filter.

## TX

`TX CONFIG 6 40` returned `channel=6` and `freq_abs=UNKNOWN`. Channel 37 was HTTP 400. START reported `n=2560 channel=6` and `freq_abs=UNKNOWN`. STOP left the transmitter stopped. Idle status reported `channel=0`.

## Loopback

| Direction | Capture | CRC | Peak | Verdict |
|---|---|---|---|---|
| `54CE025095` TX → `54CE026242` RX | `ca779191-eb33-468d-97ba-8bdb5176fb93` | `b79f30ed` | 1003906.25 Hz, bin 514 | PASS |
| `54CE026242` TX → `54CE025095` RX | `e4bb8e59-0b45-43b2-b716-2da5717cd802` | `7d650603` | 998046.875 Hz, bin 511 | PASS |

## Not rewritten

A-2026-121 through A-2026-183 were not edited. BLE and Zigbee presets stay NOT_IMPLEMENTED. The I/Q filter stays NOT_IMPLEMENTED.
