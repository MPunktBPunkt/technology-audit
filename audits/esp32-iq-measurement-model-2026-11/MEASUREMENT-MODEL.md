# ESP-IQ Burst RF Measurement Model (A-2026-131)

Derived from A-2026-126…130. Not a greenfield architecture rewrite.

## 1. Measurement quantities

| Quantity | Definition | Epistemic |
|----------|------------|-----------|
| Sample Rate | CAP16 rate code → 80/40/16 MS/s | FACT |
| Capture Length | N samples (≤16380) | FACT |
| Tune Frequency | Wi-Fi channel MHz command / metadata | FACT as command; abs LO UNKNOWN |
| Relative Frequency | FFT bin vs DC (BB) | FACT pipeline |
| Absolute Frequency | LO + relative | **UNKNOWN** without cal |
| Amplitude | int8 / relative dBFS / RMS | FACT relative; dBm UNKNOWN |
| Noise Floor | median spectral dBFS | FACT relative |
| Saturation | RMS ≥ 170 gate | FACT operational |
| Dynamic Range | limited by int8 + AGC | INFERENCE |
| Bandwidth (trusted) | **±5 MHz** (10 MHz total) | FACT A-127 |
| Bandwidth (digital) | ±Fs/2 | FACT math |
| Timestamp | host/capture time | PARTIAL / UNKNOWN precision |
| Trigger Position | software arm/burst; no HW pretrigger FACT | FACT limit |
| Pretrigger / Posttrigger | post-hoc selection / burst-loop approx | FACT A-126 |

## 2. Frequency model

```text
absolute_RF_Hz = LO_Hz + f_bb_Hz
```

- `f_bb_Hz`: MEASURED from IQ FFT (relative).
- `LO_Hz`: **UNKNOWN** as calibrated physical carrier; UI may show commanded tune MHz as **label only**.
- Do not promote NCO/TX commanded Hz to absolute RF FACT.

## 3. Bandwidth model (A-127 referenced)

| Layer | Value | Status after A-128…130 |
|-------|-------|------------------------|
| Nominal sample BW | ±40/20/8 MHz | unchanged FACT |
| Observed CW location | −30…+20 MHz | unchanged FACT |
| Usable (clean frames) | exclude sat / near-DC traps | reinforced by A-128/130 sat |
| **Trusted analysis** | **±5 MHz** | **confirmed** — not expanded/refuted |

A-128 GFSK/tones operate inside ±5 MHz. A-129 2 Mchip/s fits inside. A-130: ambient gap ≠ BW limit.

## 4. Burst model

```text
ARM → TRIGGER(software) → PRETRIGGER(approx/post-hoc) → EVENT → POSTTRIGGER → FREEZE → ANALYZE
```

Limits: CAP16 snapshot length; UART/IQTX transport of finished bursts; empty_capture class (A-122/123); no true on-chip pretrigger ring (A-126).

## 5. Evidence / capture metadata (mandatory)

| Field | Required |
|-------|----------|
| capture_id | Y |
| device / board id | Y |
| firmware + esp-sdr pin | Y |
| sample_rate_hz / rate_code | Y |
| sample_format (`cap16_i_negq_int8`) | Y |
| tune_mhz (commanded) | Y |
| capture_length N | Y |
| trigger mode | Y |
| timestamp | Y (best-effort) |
| saturation / RMS | Y |
| calibration_state | Y (`relative_bb_only` default) |
| source (`serial_cap16`/`iqtx`/`iqcap`) | Y |
| payload CRC/sha256 | Y |

## 6. Analyzer views (capability-gated)

| View | Allowed now | Mark |
|------|-------------|------|
| Spectrum FFT | Y inside trusted ±5 MHz guide | hatch outside |
| Waterfall burst rows | Y | EXPERIMENTAL persistence |
| IQ / constellation | Y relative | no abs phase cal |
| Burst event center | Y software | EXPERIMENTAL pretrigger |
| Decoder BLE controlled | Y | FACT path |
| Decoder BLE ambient | N as default | EXPERIMENTAL / UNVERIFIED |
| Decoder 802.15.4/Zigbee | N | not a capability |

## 7. Architecture decision (Phase 14)

**Load-bearing now**

- Burst CAP16/IQCAP/IQTX
- Relative spectrum/IQ views with trusted ±5 MHz overlay
- Saturation gating
- Controlled GFSK BLE tools
- TX class: programmable narrowband IQ burst (lab)

**Experimental / UNVERIFIED**

- Ambient BLE CRC
- Arbitrary IQ TX fidelity suite
- Soft pretrigger arm loops
- SoftAP/edge energy analytics

**Must not appear as capabilities**

- Continuous 80 MS/s SDR
- Calibrated dBm / absolute Hz
- Zigbee interoperability
- Full ±40 MHz trusted analysis
