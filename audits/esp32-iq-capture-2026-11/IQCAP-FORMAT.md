# IQCAP — Offline capture container (draft v0)

```yaml
audit: esp32-iq-capture-2026-11
status: draft
goal: Reload identical analysis without the ESP32
```

## Design principles

- Raw payload preserved bit-exact (CAP16 bytes as received **or** decoded int8 I/−Q — choose one and lock)  
- Header carries all decode assumptions  
- CRC/hash over header+payload for integrity  
- Simple enough for C# BinaryReader  

**Recommendation v0:** store **wire bytes** (CAP16) + metadata; decoder is pure function of header.

## Layout (draft)

```text
Offset  Size   Field
0       5      Magic "IQCAP"
5       1      version = 1
6       2      header_len (LE)
8       …      UTF-8 JSON header (padded to header_len)
…       N      payload bytes
…       4      CRC32 zlib of (header_bytes || payload)
```

### JSON header keys (required)

| Key | Example | Notes |
|-----|---------|-------|
| `center_frequency_hz` | 2442000000 | |
| `sample_rate_hz` | 80000000 | |
| `sample_count` | 4096 | |
| `capture_us` | 53 | from DATA line |
| `wire_format` | `cap16_i_negq_int8` | |
| `q_negated_on_wire` | true | |
| `fw_version` | `{…}` | VERSION? JSON |
| `device` | `.88` / MAC | optional |
| `timestamp_utc` | ISO-8601 | host clock |
| `source_audit` | `A-2026-124` | |
| `sha256_payload` | hex | optional double-check |

### Filename convention

```text
capture_<MHz>MHz_<Msps>Msps_<UTC>.iqcap
```

e.g. `capture_2442MHz_80Msps_2026-11-29T120000Z.iqcap`

## Non-claims

IQCAP does **not** imply calibrated amplitude or protocol decode.
