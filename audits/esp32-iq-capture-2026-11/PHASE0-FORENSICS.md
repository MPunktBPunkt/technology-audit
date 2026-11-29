# Phase 0 — Bestandsaufnahme (Desk)

```yaml
audit: esp32-iq-capture-2026-11
audit_id: A-2026-124
pin: ESPARGOS/esp-sdr@3ab3b65
updated: 2026-11-29
```

## Schichtentrennung

| Schicht | Was es ist | Wo | Für Tool v1 |
|---------|------------|-----|-------------|
| S3 RF/Modem | Vendor PHY RX | silicon + libphy | **nicht anfassen** |
| IQ capture mechanism | Dump engine → SRAM | `receiver.c` / regs `0x60033d5c`, bank `0x3fcd0000` | **reuse via FW** |
| SRAM | Fixed aperture / banks | `0x3fcd0000` (S3 snapshot) | **reuse** |
| Firmware | Radio init, FREQ, CAP*, SPEC, lease | esp-sdr burst image | **reuse binary @ pin** |
| Transport | Line protocol + binary DATA | USB CDC / UART 2 Mbaud | **reuse protocol** |
| Host protocol client | ASCII cmds + CRC32 payload | esp-web-sdr / scripts / A-121 lab | **vereinfachen → C#** |
| Visualization | FFT / plots | WebSDR / A-121 host FFT supplemental | **neu (C#)** |

## Firmware (minimal needed)

| Capability | Command / mechanism | Status |
|------------|---------------------|--------|
| Radio init / lease | first cmd takes lease; `RELEASE` | FACT protocol |
| Frequency | `FREQ <MHz>` | FACT; PLL lock not guaranteed |
| Capture length / rate | `CAP16 <n> <rate>` | FACT; rates in `LIMITS?` |
| IQ format on wire | `(I, -Q)` signed; CAP16 = int8 pairs | FACT protocol.md |
| SRAM / dump | internal to FW | FACT A-2026-121 |
| USB / UART | `TRANSPORT?` | FACT; A-121 UART CAP16 + USB SPEC |
| CRC | zlib CRC32 on payload | FACT protocol.md |
| Sync after reset | `SYNC <nonce>` | FACT |

**Out of v1 FW path:** IQS continuous stream, S31 Eth stream, Web UI, full CAP20 unless needed for TX fidelity.

## Host (minimal needed)

| Piece | Action |
|-------|--------|
| Open serial (ACM UART or native USB) | neu C# |
| SYNC / INFO / VERSION? / FREQ / CAP16 | neu, protocol subset |
| Read `DATA n crc us` + exact byte count | neu |
| CRC verify | neu (zlib poly) |
| Decode int8 `(I,-Q)` → complex | neu; **explicit conjugate undo** |
| Save raw + IQCAP | neu |
| FFT / plots | neu |

## Captures already proven (A-2026-121)

| Mode | Duration (math) | Lab |
|------|-----------------|-----|
| 4096 @ 80 MS/s (rate 0) | ≈ 51.2 µs | CAP16 3/3 MEASURED |
| 16380 @ 16 MS/s (rate 6) | ≈ 1.024 ms | used in A-2026-122 real RF |

**Nyquist note:** 80 MS/s ⇒ theoretical ±40 MHz around LO — **not** automatically usable analog BW. Measure vs SA (`VALIDATION.md`). Class: UNKNOWN until Lab.

## h0m3us3r/eSpDR

Provenance / high-rate+FPGA contrast — **not** required for S3 burst CAP16 tool path (A-2026-121 already closed on ESPARGOS pin).
