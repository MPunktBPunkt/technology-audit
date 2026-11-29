# HOST-PLAN — C# / .NET v1

```yaml
audit: esp32-iq-capture-2026-11
language: C# / .NET
ui: CLI first; optional simple GUI later
```

## Why C#

Existing lab skillset; good SerialPort/USB CDC story; FFT libs available; later optional tie-in to other .NET lab tools — **not** a hard dependency on iDriveSim.

## Modules

| Module | Responsibility |
|--------|----------------|
| `SerialEspSdr` | SYNC, cmds, read DATA+payload, CRC |
| `Cap16Decoder` | wire → complex; explicit Q undo |
| `IqcapIO` | save/load draft format |
| `FftSpectrum` | window + FFT + dBFS axis |
| `Plots` | spectrum, waterfall, I/Q time, IQ scatter, phase/inst-freq |
| `Cli` / `Ui` | freq, rate, length, Capture, Save, Load, Continuous=*burst loop* |

## UI sketch (later)

```text
ESP32 IQ Analyzer
Port / Freq / Rate / Samples
[Capture] [Save] [Load] [Burst-loop]
Spectrum | Waterfall | IQ scatter | I/Q time | Phase helpers
```

## Continuous button meaning

**Not** 80 MS/s streaming. Means: repeated CAP16 bursts → waterfall rows.

## Libraries (candidates — decide at impl)

- `System.IO.Ports` or serial via OS ACM path  
- FFT: MathNet.Numerics / custom radix-2 for small N  
- Plot: ScottPlot or Skia — pick one in Phase 1 code  

## Success path (code)

1. Connect → SYNC → INFO/VERSION match pin  
2. FREQ → CAP16 → CRC OK  
3. Decode → IQCAP save  
4. FFT spectrum render (relative dBFS)  
5. Reload IQCAP → identical spectrum hash
