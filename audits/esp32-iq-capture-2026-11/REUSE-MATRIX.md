# Reuse-Matrix — A-2026-124

```yaml
updated: 2026-11-29
rule: Prefer reuse of proven A-2026-121 path; no unnecessary frameworks.
```

| Komponente | Übernehmen | Vereinfachen | Neu schreiben | Begründung |
|------------|------------|--------------|---------------|------------|
| S3 IQ Capture (dump engine) | **ja** (via FW) | — | nein | A-2026-121 FACT; undoc regs fragile |
| SRAM handling | **ja** (in FW) | — | nein | Fixed aperture; host never maps SRAM |
| CAP16 framing | **ja** (protocol) | Host parser only | — | Documented + Lab CRC PASS |
| USB/UART transport | **ja** | C# SerialPort subset | — | Same line protocol |
| CRC32 | **ja** (zlib poly) | — | Host impl | Spec in protocol.md |
| IQ decoder | Konzept | Explicit `(I,-Q)`→`(I,Q)` | **C#** | Must not silent-swap |
| FFT | Konzept (A-121 supplemental) | — | **C#** | Relative dBFS |
| Waterfall | — | — | **C#** | Burst frames / multi-capture |
| I/Q plot / scatter | — | — | **C#** | Label as complex-plane, not QPSK |
| Phase / inst. freq helpers | — | — | **C#** | For GFSK later; no BLE decode |
| Storage format | Raw CAP blob optional | — | **IQCAP** | Offline SoT for tool |
| GUI | — | Minimal WinForms/WPF/MAUI later | **C#** | v1 can be CLI+plots first |
| esp-web-sdr / Soapy | nein | — | — | Out of scope v1 |
| New dump firmware | nein unless kill | — | only if justified | Default: keep pin |

## Empfehlung Phase 0

```text
existing ESP-SDR S3 burst firmware @ 3ab3b65
        +
minimal C# capture client
        +
own visualization + IQCAP
```

Eigene Firmware nur wenn Host-Pfad an FW-Grenze scheitert (dokumentierter Kill).
