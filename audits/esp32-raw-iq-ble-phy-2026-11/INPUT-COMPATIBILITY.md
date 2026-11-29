# INPUT-COMPATIBILITY — A-2026-122

No requirements invented from “generic SDR”. Tags: **FACT** / **INFERENCE** / **UNKNOWN** / **REJECTED**.

| Software | PHY | Input | Sample rate | IQ format | Continuous? | BLE 1M | Reuse effort | Tag notes |
|----------|-----|-------|-------------|-----------|-------------|--------|--------------|-----------|
| libbtbb | BR + LE packet | Symbols / pcap | N/A (bit layer) | N/A | N/A | Packet/CRC **after** demod | **B** (wire symbols) or need demod first | **FACT**: no IQ demod in tree |
| gr-bluetooth | BR + **LE** | `gr_complex` | Configurable; `SYMBOL_RATE=1e6`; `d_samples_per_symbol` | Complex float (GR) | Stream or file | **Yes** in code | **C** port to modern GR + **B** file source from normalizer | **FACT** LE path; archived = maint risk |
| GNU Radio core | Blocks only | Complex | User | `complex64` etc. | Both | No built-in BLE | **D** assemble GFSK+corr | **INFERENCE** |
| SoapyESPSDR | — | Soapy stream | 4–40 MS/s (S31) | Device-native | Continuous | Host path only | N/A for S3 CAP | **REJECTED** as S3 CAP path |
| esp-sdr-bridge | — | SpyServer / rtl_tcp | ≤250 kS/s out | int16/u8 | Continuous | **No** at shipped rates | Transport only | **REJECTED** for BLE 1M rate |
| CAP16 dump (esp-sdr) | Capture | Frame+CRC payload | Internal 16/40/80 MS/s | int8 `(I,-Q)` | Snapshot | Possible if window ≥ packet | **B** normalizer | **FACT** format from A-2026-121 |
| SigMF (candidate) | Meta | File | Declared | cf32/ci8… | File | Via tools that read SigMF | **B** emit SigMF | **UNKNOWN** until emitter written |

## Gap summary (central)

```
ESP-SDR CAP16 (I,-Q) int8  ──[normalizer B]──►  complex float @ fs
                                                      │
                    ┌─────────────────────────────────┼─────────────────────┐
                    ▼                                 ▼                     ▼
             gr-bluetooth LE                    custom GFSK (D)      libbtbb symbols
             (archived, effort C)               if port fails         (needs bits first)
```

**How much new software?** Desk answer: **adapter + likely GR port or small GFSK front-end**; full PHY rewrite (**E**) **not** justified yet. Continuous high-rate Soapy-on-S3 **does not exist** in SoapyESPSDR; IQS bridge rate **blocks** live BLE 1M — prefer **long CAP snapshots** or a future higher-rate stream (out of scope until CAP PoC fails).
