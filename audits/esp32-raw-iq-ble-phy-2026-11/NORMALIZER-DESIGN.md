# NORMALIZER-DESIGN — A-2026-122

**Goal:** ESP-SDR RAW → Normalized complex IQ. **Not** a BLE decoder.

```
ESP-SDR CAP16 frame
        │
        ▼
  ESP-SDR Parser  (CRC check, strip header)
        │
        ▼
  Sign/order fix  (I, −Q) int8 → complex(I, Q) or document keep
        │
        ▼
  Scale → float32 complex  (e.g. /128.0)
        │
        ▼
  Emit + metadata
        ├── sample_rate_hz   (commanded CAP rate)
        ├── center_frequency_hz
        ├── timestamp_host
        ├── iq_convention    ("I,-Q_int8_source")
        ├── n_samples
        └── audit_ids        (A-2026-121 / A-2026-122)
```

## Format preference (investigate, don’t assume)

| Format | Fit | Decision lean |
|--------|-----|---------------|
| **SigMF** | meta + binary; tool ecosystem | **Preferred** if emitter cost low |
| WAV complex | limited meta | Fallback |
| GNU Radio `file_source` cf32 | Direct into gr-bluetooth | **Preferred consumer path** |
| SoapySDR source | Needs live device | Not for CAP files |
| Custom `.iq` + YAML | Minimal | OK if SigMF deferred |

## Interface contract (v0)

| Field | Type | Required |
|-------|------|----------|
| `samples` | `complex64[]` length `n` | yes |
| `sample_rate_hz` | float | yes |
| `center_frequency_hz` | float | yes |
| `iq_from_cap_convention` | string | yes |
| `source_capture_id` | string | yes |
| `crc_frame_ok` | bool | yes |

## Explicit non-goals

- GFSK / AA / CRC
- Channel hopping
- Continuous stitching of multiple CAPs (document gaps instead)

## Next implementation gate

Implement normalizer only after this design is accepted in SoT; first consumer = synthetic file, second = A-2026-121 CAP re-encode, third = longer CAP for BLE window.
