# RX dump versus TX / NCO

Read from `whstudio123/esp32-iq-tx` @ `cf88cb6` `firmware/src/targets/esp32s3.c`, the esp-iq lab harness `lab/nco_iq_tx_idf/main/nco_iq_tx_main.c`, and the RX files in [FREQ-CALLCHAIN.md](FREQ-CALLCHAIN.md). `lozaning/ESP32SDR` @ `dbff7bb` has an S3 `set_chanfreq` receiver and no NCO playback in the files that matched `NCO` / `0x62`. It does not add a second LO formula.

## Two chains

```
RX (esp-iq CAP16)
  FREQ MHz
    → set_chanfreq(mhz, 0)
    → PBUS RX on, TX tone stopped
    → DUMP_CTRL 0x60033d5c
    → SRAM 0x3fcd0000
    → pack_iq8

TX (esp32-iq-tx S3)
  Wi-Fi channel, or the lab FREQ override
    → set_chanfreq(2412+5*(ch-1), 0)     /* iq_backend_start */
    → rom_dac_rate_set, force_txon, esp_phy_wifi_tx_tone(channel)
    → clear bit 18 at 0x60006040, 0x60006044, 0x6000604c
    → PLAY 0x60033d64  (not the dump register)
    → SRAM 0x3fcd0000 owned for playback
```

The lab harness `FREQ <mhz>` stores an override and, when the MHz is on the Wi-Fi grid, also sets the channel so `esp_phy_wifi_tx_tone` stays coherent. The comment in that file calls the override experimental and says the tone prep still uses the channel. `NCO 0|1` only calls `iq_tx_set_nco_clear`. `PEEKNCO` reads the three addresses above. It does not read `0x63` and it does not return the RX LO.

## What "NCO ≠ RX LO" means after this read

| Statement | Status |
|-----------|--------|
| The CAP16 path never writes `PLAY` `0x60033d64` and never clears the three NCO bits | FACT |
| The TX path never writes `DUMP_CTRL` `0x60033d5c` as a capture | FACT (`iq_backend_start` writes `ADC` `0x60033d5c` to 0, then arms `PLAY`) |
| A `.89` NCO or `wifi_tx_tone` word is not a readout of the RX PLL | FACT |
| TX and RX use different functions for the RF center | FACT they are different call sites. Both call the **same** ROM symbol `set_chanfreq` when they want a channel. |
| Therefore a tone from `.89` is an independent measurement of the RX LO error | REJECTED. The tone sits on a TX `set_chanfreq` / channel tone. A shared ROM error would appear on both sides and cancel in a loopback. A-134 already refused `.89` as an absolute RX anchor. This source agrees. |

DAC clocks in the TX file: `rom_dac_rate_set(1)` at 40 MS/s and `0` at 80 MS/s, with bit 15 of the **playback** word set only for the 80 MS/s case. Those are TX rates. They are not CAP16 rate codes 0/1/6.

Sample cap on that TX backend is 16128 and a multiple of 256 in the lab loader, not 16380. Another sign the playback buffer policy is not the RX `IQ_WORDS` policy, even though the SRAM base address is the same `0x3fcd0000`.

## Ownership

RX snapshot sets SRAM owner nibble to `4` for the dump, then restores the previous value. TX sets owner to `owner_idle | 4` for playback and clears it in `iq_backend_stop`. Same bank, two owners, not two LO registers. Running both at once is not what either file does.
