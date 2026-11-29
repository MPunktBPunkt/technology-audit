# Architecture — IQ Capture Tool

```yaml
audit: esp32-iq-capture-2026-11
```

```text
                    ESP32-S3 RF Lab Node
                ┌─────────────────────────┐
                │  PHY / RF               │
                │  ┌──────┐   ┌────────┐  │
                │  │  RX  │   │  TX*   │  │
                │  │ dump │   │ A-123  │  │
                │  └──┬───┘   └───┬────┘  │
                └─────┼───────────┼───────┘
                      │           │
                      │ CAP16     │ RF (attenuated)
                      ▼           ▼
                 USB/UART    second S3 RX (optional)
                      │           │
                      └─────┬─────┘
                            ▼
                     C# IQ Capture Tool
                            │
              ┌─────────────┼─────────────┐
              ▼             ▼             ▼
           Spectrum     Waterfall    IQ / phase
              │
              ▼
            IQCAP (offline)
```

\* TX = A-2026-123; this audit builds the RX/viz instrument only.

## Pipeline (v1)

```text
FREQ / CAP16
  → DATA header + binary
  → CRC32 verify
  → int8 (I, -Q) pairs
  → complex: I + j*(-(-Q)) = I + jQ   [explicit]
  → optional window → FFT → |X| dBFS
  → plots + IQCAP save/load
```

## Non-goals in diagram

- Continuous 80 MS/s USB pipe  
- Absolute dBm meter  
- BLE packet decoder (A-2026-122 remains separate consumer of IQCAP)
