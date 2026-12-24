# IQ-FORMAT — Host decode contract

```yaml
audit: esp32-iq-capture-2026-11
cross_ref: audits/esp32-raw-iq-modem-capture-2026-11/IQ-FORMAT.md
```

## On-chip word (not usually exported by CAP16)

I[9:0], Q[19:10] signed 10-bit + gain[27:20] — A-2026-121 FACT (upstream).

## CAP16 on the wire

| Field | Encoding |
|-------|----------|
| Pair | 2 bytes per sample |
| Byte0 | signed int8 = upper 8 bits of I |
| Byte1 | signed int8 = upper 8 bits of **−Q** |

**Rule:** decode `I = b0`, `Q = -(b1)` for standard complex `I + jQ`.  
Never silently leave conjugate; document in IQCAP metadata (`q_negated_on_wire: true`).

## Host complex model

```text
Sample[n] = I[n] + j Q[n]   (float32 after scale)
scale: int8 / 128.0  (relative; not dBm)
```

## Metadata required with every capture

- center_frequency_hz (from FREQ cmd)  
- sample_rate_hz (from rate code)  
- sample_count  
- capture_microseconds (from DATA header)  
- transport (UART/USB)  
- firmware VERSION json  
- wire_format: `cap16_i_negq_int8`
