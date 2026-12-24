# Lab-Gate — Minimal Raw-I/Q Tests (kein BLE)

```yaml
audit: esp32-s3-tx-phy-2026-11
gate: IQ after Polar+Tone PASS (LAB-GATES Gate 1–2)
board_tx: ESP32-S3 .88
rx_preferred: second S3 + esp-sdr CAP16/SPEC  OR  lab SDR
rx_tool: A-2026-124 esp32-iq-capture (C# IQCAP/Spectrum) when available
legal: attenuated / shielded / cabled only
```

See also: [`../esp32-iq-capture-2026-11/`](../esp32-iq-capture-2026-11/) for the reusable RX visualization instrument.


## Firmware choice (vor Umflash)

| Option | Pin | Warum |
|--------|-----|-------|
| **A (empfohlen Desk)** | `esp32-iq-tx` @ `cf88cb6` S3 backend | klarer API: load/start_loop/stop; 3× NCO clear; dokumentierte regs |
| **B** | `esp32-sdr-trx` `research/iq-tx` `TX=1 IQTEST=1` | volle `IQ_OP_*` Kontrolle; Polar parallel; bit19=hold Modell |
| **Nicht** | esp-sdr RX image | kein TX-Playback |

Nach Runs: FW-Pin, `iq_tx_status`/VERSION, Capture-Hashes dokumentieren. `.88` war A-121 esp-sdr — Restore planen.

## Architektur

```text
ESP32-S3 TX (.88)  --RF (attenuated)-->  ESP32-S3 RX  --> CAP16/SPEC --> offline IQ/spectrum
```

Dokumentieren: TX LO/channel, RX CF, attenuation, timestamps, buffer length, configured rate.

## Abbruch vor BLE

Kein BLE solange unklar: Sampleformat, Layout, Trigger, RF-Aktivierung, effektive Rate, Burst-Limit, S3-Zugehörigkeit.

---

## IQ-01 — Constant IQ

| | |
|--|--|
| Buffer | `I=A`, `Q=0` (und Variante `I=A,Q=A`) packed IQ10; A∈{50,100,150} |
| Expect | reproduzierbarer RF-Zustand (meist LO/DC-carrier shift vs idle) |
| Pass | RX sieht Änderung vs ENGINE-OFF / zeros; repeatable 3× |
| Fail→ | Keying/NCO/bank (Fall C) |

## IQ-02 — Complex Tone

| | |
|--|--|
| Buffer | `I=A cos(2π f n / Fs)`, `Q=A sin(...)`; f∈{2.5,5} MHz; Fs=40 e6 first |
| Expect | Linie bei LO±f (crystal offset ok) |
| Pass | Offset folgt f; rate bit / `set_sample_rate` halves offset when 40↔80 if Stage6 holds |
| Fail→ | rate claim / filter roll-off |

## IQ-03 — Conjugate Tone

| | |
|--|--|
| Buffer | same as IQ-02 with `Q → -Q` |
| Expect | Linie auf **andere** Seite von LO |
| Pass | unambiguous side swap vs IQ-02 |
| Meaning | supports complex (I,Q) path, not real-only |

## IQ-04 — Phase Inversion

| | |
|--|--|
| Buffer | tone; then `I,Q → -I,-Q` (180°) |
| Expect | messbare Änderung (carrier null / phase vs reference) — spectrum may be weak; prefer coherent RX or relative to IQ-02 |
| Pass | deterministic difference vs non-inverted under same RX |

## IQ-05 — Known Short Sequence

| | |
|--|--|
| Buffer | fixed PR / step sequence length N∈{256,1024,4096,16128}; hash recorded |
| Expect | reproducible burst duration ≈ N/Fs; spectral shape stable |
| Extra | measure seam if MCU re-trigger or iq-tx loop; note buffer-rate spurs |

## Messgrößen (alle Tests)

carrier frequency · frequency offset · amplitude (relative) · burst duration · occupied BW · spectral shape · repeatability · buffer seam · phase continuity (soweit RX zulässt)

## Desk → Lab mapping

| Desk claim | Primärtests |
|------------|-------------|
| A/E/F/G engine | IQ-01 done-bit + RF gate |
| H NCO bit18 | IQ-02 with/without clear |
| C/D arbitrary IQ | IQ-02 vs IQ-03 vs zeros |
| I rate | IQ-02 @ 40 and 80 |
| J size | IQ-05 length ladder |
| K loop vs burst | iq-tx `start_loop` duration vs single-shot; sdr-trx re-trigger seam |
