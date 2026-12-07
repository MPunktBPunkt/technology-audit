# Evidence

| ID | Record | Status |
|----|--------|--------|
| EVID-182-VIEWS | Browser views of one CAP16 analysis, USB 54CE026242, 2026-12-07 | pass |
| EVID-182-LOOP | Both loopback directions after the view change, 2026-12-07 | pass |

The product commit is esp-iq `4a0b93f85d6372886bb22fc58c12ce64e09f87b9`. Firmware stayed 0.4.0 and was not flashed. esp-capability stayed `ae7d2cb`. The note in the product repo is `docs/evidence/analysis-views/REPORT.md`.

## Views

Headless Chromium at 1280×900 and 390×844. READ on USB `54CE026242` showed firmware 0.4.0.

The first ACQUIRE was capture `004862ca-353b-43ff-bcf3-7998b6734285`. Spectrum, Constellation, I/Q, I Spectrum, Q Spectrum, and the result summary kept that id. The acquire count stayed 1.

The second ACQUIRE was capture `e30633d4-bce1-48b8-8e29-21ab19603ae6`. Constellation and I/Q then showed that id. The acquire count was 2. At 390 px a further view change did not acquire.

That second capture is 16380 samples at 16 MS/s, CRC `d78fb3d2`, FFT 8192 Hann, resolution 1953.125 Hz, peak −7921875 Hz, bin 4136. The constellation arrays are the I/Q samples. Modulation is null. I Spectrum peak −7486328.125 Hz and Q Spectrum peak −7921875 Hz use the same capture id. Symbol rows are null. Every result-summary value is null.

The channel line showed View 0.000 MHz, Span 16.000 MHz, and CH 1 · 2412 MHz cmd. The command label is not the peak.

## Loopback

| Direction | Capture | CRC | Peak | Verdict |
|---|---|---|---|---|
| `54CE025095` TX → `54CE026242` RX, first | none | none | none | FAIL, `ERR incomplete` |
| `54CE025095` TX → `54CE026242` RX, repeat | `5eb2f0bf-b8f5-4f16-baa9-50a86e4050cc` | `e872bbdd` | 998046.875 Hz, bin 511 | PASS |
| `54CE026242` TX → `54CE025095` RX | `dc34bdcb-0506-493c-82cf-d981b47f35ad` | `7661c24c` | 1003906.25 Hz, bin 514 | PASS |

Both passing captures are 16380 samples at 16 MS/s, FFT 8192 Hann, resolution 1953.125 Hz.

## Not rewritten

A-2026-121 through A-2026-181 were not edited. No EVM, MER, dBm, or EIRP was reported as measured. PHY stays NOT_PROVEN.
