# Phase 1 — Deep TX Forensics (Desk)

```yaml
audit: esp32-s3-tx-phy-2026-11
audit_id: A-2026-123
phase: 1
updated: 2026-11-29
pins:
  jochenhammes/esp32-sdr-trx research/iq-tx: 6de35a5
  whstudio123/esp32-iq-tx: cf88cb6
  lozaning/ESP32SDR: dbff7bb
epistemic: Desk only — no MEASURED on .88
```

## Primärfrage (Kurzantwort)

**Desk:** Es gibt einen **separaten Vendor-`dactrig`-Playback-Contract** auf dem ESP32-S3 (`0x60033D64` ← SRAM bank2 `0x3FCD0000`, packed I10/Q10). Das ist **nicht** Polar und **nicht** Wi‑Fi-Tone-Keying.

Ob daraus **beobachtbares RF** wird, hängt von einer **RF-Bring-up-Kette** ab (Tone/PA keying + Bank-Grant + **NCO enable clear**). Ohne NCO-Clear sieht man oft nur den CW/LO-Träger — das erklärt plausibel den ESP32SDR-Negativpfad, **ersetzt ihn aber nicht** ohne eigenes Lab.

**Grenzen (Desk, upstream+code):** endlicher SRAM-Burst (typ. ≤16384 komplexe Words @ konfigurierter Rate), MCU-Retrigger mit Seam; CPU/GDMA-Refill während Playback **korrupt** (sdr-trx E1/E2). `esp32-iq-tx` beansprucht zusätzlich **Hardware-Loop desselben Buffers** (bit19) — Semantik von bit19 ist zwischen Projekten **konfliktär**.

---

## A–M Antworten

| # | Frage | Desk-Status | Kurz |
|---|-------|-------------|------|
| **A** | Spezieller IQ/DAC-Playback? | **FACT (code)** | `mac_common:dactrig` / `0x60033D64`; iqtest + esp32s3 backend |
| **B** | RF-TX-Pfad aktiviert? | **HYPOTHESIS** (upstream) / **UNKNOWN** (own) | Nur mit Keying+NCO-clear+bank grant; sonst Engine≠RF |
| **C** | I und Q unabhängig? | **FACT (code)** | packing I[9:0], Q[19:10]; modes CONST/ROTATOR/RAW |
| **D** | Arbitrary complex vs Testformat? | **FACT (code)** arbitrary pack; **HYPOTHESIS** RF | Code akzeptiert beliebige packed Words; RF-Arb. braucht B |
| **E** | Sample-Ort? | **FACT (code)** | Bank2 `0x3FCD0000`…`0x3FCDFFFF` (64 KiB); grant `0x600C101C=4` |
| **F** | Playback-Start? | **FACT (code)** | Write count/rate → set bit31; poll bit18 done; clear run |
| **G** | Rolle `dactrig`? | **FACT (code/disasm)** | Vendor helper programmes `0x60033D64` + fills ramp; twin of `adctrig` |
| **H** | `0x60006040` bit18? | **INFERENCE** | Tone-generator **enable**; clear nach Keying → IQ statt CW (author+code comments) |
| **I** | Sample-Rate? | **INFERENCE** | bit15: 0→40 / 1→80 Msps + `rom_dac_rate_set`; configured ≠ measured DAC clock |
| **J** | 16384-Grenze? | **FACT (code)** max words; layout = 16384 **complex** | count−1 in [13:0]; 16384→wrap/never completes (Stage6) |
| **K** | Burst vs Loop/DMA? | **INFERENCE** | sdr-trx: no loop, MCU re-trigger; refill REJECTED; iq-tx: claims HW loop bit19 |
| **L** | Auf ESP32-S3? | **FACT (code scope)** | Beide Repos target S3; own `.88` unproven |
| **M** | Belegter RF-Ausgang? | **INFERENCE** (author) / **UNKNOWN** (KB own) | Pluto/HackRF logs in IQ-TX-PHASE-A — not our MEASURED |

---

## Rekonstruierte Sequenz (research/iq-tx)

```text
IQ source (host ops / iq_fill / LDI+LDQ)
        ↓
sample words in CPU
        ↓
SRAM bank2 @ 0x3FCD0000   [E]
        ↓
0x600C101C bank grant = 0x4 (after keying)   [E]
        ↓
0x60033D64 dactrig/PLAY: count-1 | rate | run   [F,G]
        ↓
NCO: clear bit18 @ 0x60006040 (+ iq-tx also 044/04c)   [H]
        ↓
RF chain keyed: start_tx_tone_step / phy_txtone_start / wifi_tx_tone   [B]
        ↓
RF output (author-claimed sidebands)   [M]
```

### Übergangs-Tabelle

| Übergang | Codebeleg | Register | Bits/Wert | Funktion (claimed) | Klasse |
|----------|-----------|----------|-----------|--------------------|--------|
| Fill bank2 | `radio.c` `iq_fill` | `0x3FCD0000` | word=`I&0x3FF \| (Q&0x3FF)<<10` | packed IQ10 | **FACT (code)** |
| Bank grant | `IQ_OP_KEY` | `0x600C101C` | low bits `4` = bank2 | SRAM ownership → RF engine | **FACT (code)**; RF need **HYP** |
| Key chain | `start_tx_tone_step(1,0,g,…)` | via libphy; touches `0x60006040` | a=1 enables tone NCO | PA/TX chain on; CW if NCO left on | **FACT (code call)** |
| NCO clear | `scripts/iqtest.py` `Esp.key(tone_off)`; esp32s3.c | `0x60006040` [& `044`,`04c`] | `&= ~(1<<18)` | disable tone gen so DAC IQ reaches RF | **INFERENCE** (author+comments); bit meaning not vendor-doc FACT |
| PLAY program | `iq_play` | `0x60033D64` | [13:0]=n−1; [15]=rate; [18]=done RO; [19]=hold?/[loop?]; [31]=run | start burst, poll done | **FACT (code)**; bit19 **CONFLICT** |
| Rate clock | esp32-iq-tx `rom_dac_rate_set` | ROM + bit15 | 1→40 Msps, 0→80 Msps | DAC clock config | **FACT (code)** pairing; rate **INFERENCE** |
| ADC off | esp32s3.c | `0x60033D5C=0` | stop capture | prevent bank overwrite | **FACT (code)** |

---

## `dactrig` @ `0x60033D64`

| Aspekt | Desk-Befund | Klasse |
|--------|-------------|--------|
| Name | `mac_common:dactrig` in libphy/librftest (REGISTER-MAP / Stage5) | **FACT (disasm cite)** |
| Address | `0x60033D64` (= `IQ_DAC_REG` / `PLAY`) | **FACT (code)** |
| [13:0] | word count **minus 1** (sdr-trx Stage6 / iq_play); iq-tx writes `count` then ORs flags — verify in Lab | **FACT (sdr-trx code)**; encoding parity **UNKNOWN** cross-repo |
| [15] | rate select (0=40, 1=80) with ROM clock | **INFERENCE** (author+code) |
| [18] | **done** RO while run set | **FACT (code poll)** |
| [19] | sdr-trx Stage6: **hold** (blocks start); Stage5 disasm & esp32-iq-tx: **loop** | **CONFLICT** |
| [27:20] | duplicate low 8 of count (iq-tx sets); sdr-trx: „no effect found“ | **UNKNOWN** / weak INFERENCE |
| [31] | run/start | **FACT (code)** |
| Trigger | two-write: base then `base\|1<<31`; clear run after done; rewritable for next burst | **FACT (code)** |
| ≠ RF alone | Engine can run (done-bit) **without** antenna sidebands if NCO still enabled | **INFERENCE** (Phase-A failed-then-solved log) |

**Regel:** `dactrig`/done-bit ≠ „RF IQ transmitter“. Zusätzlich nötig: TX-Keying, Bank-Grant, NCO-Disable (mind. bit18 @ `0x60006040`), sinnvolle Samples.

---

## NCO bit 18 @ `0x60006040`

| | |
|--|--|
| **Was Code sagt** | `stop_tx_tone` / tone path uses this reg; iqtest clears bit18 after key; esp32-iq-tx clears bit18 on **three** regs `040/044/04c` |
| **Author-Messung** | Mit bit18 set: starker LO/CW, keine IQ-Seitenbänder; nach clear: Seitenband @ commanded offset | IQ-TX-PHASE-A „SOLVED“ |
| **Klassifikation Bit-Funktion** | **INFERENCE:** enable des PHY-Tone-Generators (NCO), nicht generisches „TX enable“ |
| **Nicht behauptet** | Volle Vendor-Bitfeld-Doku; ob bit18 auf allen Soft-Rev gleich | **UNKNOWN** |

---

## Sample-Layout & 16384

| Frage | Antwort | Klasse |
|-------|---------|--------|
| Word | **ein** 32-bit Word = **ein** komplexes Sample | **FACT (code)** |
| Packing | I signed 10-bit [9:0], Q signed 10-bit [19:10]; upper bits 0 | **FACT (code)** `iq_fill` / `iq_tx_pack` |
| Interleave | packed in one word (not separate I/Q banks) | **FACT (code)** |
| 16384 | = 16384 complex samples = bank2 capacity used by engine | **FACT (code)** `IQ_WORDS` |
| @ 80 Msps | 16384/80e6 = **204.8 µs** | **FACT (math)** if rate claim holds |
| @ 40 Msps | 16384/40e6 = **409.6 µs** | **FACT (math)** |
| Alternativen verworfen | 8192 complex / 32768 scalars — **nicht** mit packing konsistent | **REJECTED** as layout |

esp32-iq-tx caps: `max_samples=16128`, `loop_alignment=256` → 16128/40e6 = **403.2 µs** (README OFDM example).

---

## Continuous vs Burst

| Mode | sdr-trx research | esp32-iq-tx |
|------|------------------|-------------|
| Finite burst | **yes** (primary) | yes (load then start) |
| MCU re-trigger train | **yes** (`iq_play` ms loop) + seam ~337 ns | stop/start API |
| Hardware loop same buffer | Stage6: **no** (bit19=hold) | **claims yes** (bit19=loop) |
| CPU refill while playing | **FAIL** E1 (4–12 % corrupt words) | not claimed |
| GDMA refill | **FAIL** E2 (~95 % wrong) | no IQ GDMA |
| Host stream @ 80 Msps | **impossible** (0.87 MB/s link) | not claimed |
| Continuous *new* arbitrary IQ | **REJECTED** (Desk upstream) | **REJECTED** as host-fed; loop = repeat preload |

**Desk-Formel:** „80 Msps“ = konfigurierte Playback-Rate für einen **endlichen SRAM-Burst** (≤16384 complex @ sdr-trx; ≤16128 @ iq-tx), nicht Continuous Arbitrary Streaming.

---

## esp32-iq-tx vs research/iq-tx

| | |
|--|--|
| Chip | S3 (+ S31 backend) — **FACT (code)** |
| Register | same PLAY `0x60033d64`, OWNER `0x600c101c`, bank `0x3fcd0000`, NCO clears — **FACT (code)** |
| Sample format | identical IQ10 packing — **FACT (code)** |
| RF prep | `esp_phy_wifi_tx_tone` then NCO clear — related to Stage2 keying |
| Loop | **differs** (bit19 semantics / HW loop) |
| Verdict | **same mechanism family** (dactrig/SRAM IQ playback), **related** packaging; **not identical** control policy (loop/count/max) |

ESP32SDR DAC-Negativpfad: **related hardware**, **different bring-up** (likely missing NCO clear / ownership) — see `A121-CONFLICT.md`.

---

## Entscheidungsbaum (Desk)

| Fall | Desk |
|------|------|
| **A** echter Raw-I/Q-RF-TX | **candidate** (author) → Lab-Gate IQ vorbereiten |
| **B** nur kurzer Burst | **expected default** — weiter |
| **C** Playback ohne RF | möglich wenn NCO/Keying falsch — Lab-Variante |
| **D** nicht S3 | **nein** (code S3) |
| **E** nur DAC-Testsignal | erklärt ESP32SDR-Negativ; nicht gesamte Engine |

→ **Next:** Lab-Gate Polar/Tone (Level 1–2), dann Minimal-IQ (`LAB-IQ-MINIMAL.md`). Kein BLE.
