# Evidence

| ID | Record | Status |
|----|--------|--------|
| EVID-179-SPECTRUM | Product spectrum HTTP runs, esp-iq `a139b8a`, 2026-12-07T06:08Z to 06:10Z | pass |

Firmware was the image already on the boards, esp-iq 0.4.0 from `333e114`. This run did not flash. The host under test is `a139b8a37a63642a02064f2ee4d3a1b1ba3b25ad`. esp-capability stayed `ae7d2cb`.

Devices: `.88` USB `54CE026242` on `/dev/ttyACM0`, `.89` USB `54CE025095` on `/dev/ttyACM1`.

Records in the product repo, `docs/evidence/product-spectrum/`:

| Direction | Capture | Samples | Fs | CRC | Peak from the samples | FFT bin |
|---|---|---|---|---|---|---|
| `.89` TX → `.88` RX | `4fa54cb4-6231-4ac2-9a91-601a5882aa32` | 16380 | 16000000 | `b6fce15f` | 1000000 Hz | 512 |
| `.88` TX → `.89` RX | `c0daf147-79ba-498c-b9a6-aeb2f8e760c8` | 16380 | 16000000 | `04688c4a` | 1003906.25 Hz | 514 |

The full 8192-bin series for both passes is `docs/evidence/loopback-web/latest.json`. The iqcap copies and the short `report.json` are in `docs/evidence/product-spectrum/`. Both iqcap headers keep absolute center frequency unknown. The RF label on the CAP16 command was 2412. That label is not the plotted scale. The plotted span is -8000000 Hz to 7998046.875 Hz.

## How the peak was taken

`iqviz.spectrum` on the CAP16 samples, FFT 8192, Hann, resolution 1953.125 Hz. The reported peak is the strongest shifted bin with `|f| >= 200 kHz`, and that frequency is the value stored at the plotted index. Relative level of that bin is 0 dB because the FFT is normalized to its strongest bin. The neighbors are lower. Relative dB is not dBm and not EIRP.

On `.88` TX → `.89` RX the peak is 1003906.25 Hz, two resolution steps above 1000000 Hz. On `.89` TX → `.88` RX the peak lands on the 1000000 Hz bin. A host reprocess of the A-2026-178 `.89` to `.88` bytes still returns 998046.875 Hz at bin 511. A synthetic 2 MHz buffer returns 2000000 Hz. An all-zero buffer raises `flat_fft` and is not a spectrum.

## Missed reply

`.88` TX → `.89` RX at 2026-12-07T06:09:12Z returned `no product reply`. TX had reached `STARTED` and was then `STOPPED running=0 radio_owner=tx state=stopped`. There is no capture id and no FFT for that attempt. The 06:10:02Z repeat is the pass in the table. The miss is not a spectrum.

## Browser

NOT_TESTED. This host has no Chrome, Chromium, or Firefox binary, and no Playwright browser. The page markup and script served on port 8746 contain the baseband canvas, the measurement panel, and the fill of the FFT series. Those checks are HTTP reads of the files, not a click. The PNG files are drawings of the stored arrays, not screenshots.

## Not this record

No new modulation. No sweep. No PLL or AGC change. No firmware change. No change to esp-capability. No absolute RF scale. A-2026-121 through A-2026-178 were not edited.
