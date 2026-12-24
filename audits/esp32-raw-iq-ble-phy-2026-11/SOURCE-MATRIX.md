# SOURCE-MATRIX — A-2026-122

Desk clones under `work/upstream/` (2026-11-29). Epistemic tags on each row.

| Source | Role | License | PHY / layer | Offline IQ? | Status | Tag |
|--------|------|---------|-------------|-------------|--------|-----|
| [libbtbb](https://github.com/greatscottgadgets/libbtbb) | LE + BR packet / whitening / CRC from **symbols** | GPL-2.0 | BLE packet (post-demod) | Via pcap/symbols — **not** raw IQ | Active GSG | **FACT** |
| [gr-bluetooth](https://github.com/greatscottgadgets/gr-bluetooth) | GNU Radio OOT: GFSK → multi_block; **LE** (`le_packet`, AA preamble 40 sym) | GPL-2.0 | BLE 1M demod + packet | Yes (`gr_complex` file/stream) | **Archived**; GR 3.7-era | **FACT** (code present) |
| [gr-ieee802-11](https://github.com/bastibl/gr-ieee802-11) | Wi‑Fi OFDM RX OOT | GPL-3.0 | 802.11a/g/n — **not** BLE | Complex IQ | Active (compare only) | **FACT** |
| [sdr2wifi](https://github.com/josephnef/sdr2wifi) | Offline Wi‑Fi from SDR captures | check repo | OFDM | File-based IQ | Compare only | **FACT** (cloned) |
| [SoapyESPSDR](https://github.com/ESPARGOS/SoapyESPSDR) | SoapySDR → ESP continuous | check | Transport, not PHY | Stream | **S31**, not S3 CAP16 | **FACT** |
| [esp-sdr-bridge](https://github.com/z2labs/esp-sdr-bridge) | S3 IQS → SpyServer / rtl_tcp | check | Transport | Continuous ≤250 kS/s | Active; needs IQS FW | **FACT** |
| [ESPARGOS/esp-sdr](https://github.com/ESPARGOS/esp-sdr) @ `3ab3b65` | CAP / SPEC / IQS dump engine | check | Capture source | CAP snapshot; IQS stream | Pinned A-2026-121 | **FACT** |
| A-2026-121 lab | Real S3 .88 CAP16+SPEC | — | Proven RF→IQ | CAP files on disk | Closed | **FACT** |

## What each source does *not* do

| Source | Rejected assumption | Tag |
|--------|---------------------|-----|
| libbtbb | “Decodes raw I/Q” | **REJECTED** |
| SoapyESPSDR | “Drop-in for S3 CAP16” | **REJECTED** |
| esp-sdr-bridge IQS | “Enough rate for BLE 1M” | **REJECTED** (INFERENCE from rates) |
| gr-bluetooth archived | “Unusable / discard DSP” | **REJECTED** — code still relevant for reuse/port |

## Wi‑Fi OOT (compare only)

`gr-ieee802-11` / `sdr2wifi` show Raw-I/Q→PHY as **OFDM sync + FFT + equalizer** vs BLE **GFSK + AA correlator + CRC**. Architecture lesson: BLE is lighter DSP but needs **≥~2× symbol rate** continuous or a **long enough high-rate snapshot**. No Wi‑Fi PoC in this audit.
