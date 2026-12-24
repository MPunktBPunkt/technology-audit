# Audit Campaign: ESP32.esp-iq Hub IQ Module

```yaml
id: esp32-esp-iq-2026-11
audit_id: A-2026-125
project_id: esp32-esp-iq
started: 2026-11-29
ended: null
status: active
profile: firmware
environment: desk
standard_version: "0.7.2"
standard_gaps: []
technologies:
  - esp32-undoc-iq-rx
  - esp-hub-base-template
related_audits:
  - esp32-raw-iq-modem-capture-2026-11
  - esp32-raw-iq-ble-phy-2026-11
  - esp32-s3-tx-phy-2026-11
  - esp32-iq-capture-2026-11
  - esp32-rfmonitor-2026-pilot
upstream_pins:
  ESPARGOS/esp-sdr: "3ab3b65bb62f2d9427ee33c2c3b627427e729294"
  MPunktBPunkt/ESP32.esp-hub: "1.12.0"
reuse_outcomes:
  reused:
    - esp-hub-base BaseModule / UiTab pattern (esp32.wireguard)
    - A-2026-121 CAP16 contract
    - A-2026-124 RFMonitor demarcation
  new:
    - ESP32.esp-iq hub module product
    - C-IQMOD-* claims
  not_helped: []
  process: >
    Phase 0 forensics only. Do not invent dump engine. Adapter-first.
    Keep host viz in A-2026-124. Do not fold into rfmonitor.
  decisions_touched:
    - hub-module-not-greenfield
    - not-in-rfmonitor
    - define-ESPHUB_ENABLE_IQ_MODULE
    - adapter-not-full-espsdr-copy
    - rx-first-no-tx-v1
```

## Ziel

**Leitfrage:** Wie wird Raw-IQ/CAP16 als **esp-hub Feature-Modul** aktivierbar, ohne RFMonitor zu forken und ohne die Host-Analyse in die Firmware zu ziehen?

```text
technology-audit → ESP32.esp-hub → #define IQ → ESP32.esp-iq → CAP16 → USB → esp32-iq-capture
```

## Abgrenzung

| | A-121 | A-122 | A-123 | A-124 | **A-125** |
|--|-------|-------|-------|-------|-----------|
| Fokus | Dump Lab | BLE PHY | TX | Host viz | **Hub IQ module** |

## Phase 0 Ergebnis

Siehe Produkt-Repo: `PROJECT-DECISION.md`, `docs/PHASE0-FORENSICS.md`, `docs/ESP32-IQ-MODULE-ARCHITECTURE.md`.

## Phase 1 Ergebnis (PASS)

- Vendor esp-hub-base **1.12.0** @ `8201975…` (check CLEAN, no forks)
- `ESPHUB_ENABLE_IQ_MODULE` ON/OFF S3 builds + `.88` boot/HTTP
- Claims **C-IQMOD-001**, **007–011** → FACT
- Details: product `docs/PHASE1-BUILD-VALIDATION.md` / `docs/PHASE1-BUILD-INTEGRATION.md`

## Exit-Kriterien

| # | Kriterium | Status |
|---|-----------|--------|
| 1 | esp-hub-base 1.12.0 vendored; sync check CLEAN; no core forks | erfüllt (Phase 1) |
| 2 | S3 Build OFF (`ESPHUB_ENABLE_IQ_MODULE=0`) PASS | erfüllt |
| 3 | S3 Build ON PASS + IqModule init observable on `.88` | erfüllt |
| 4 | Hub WiFi/Web/Heartbeat regression still ready | erfüllt |
| 5 | Real CAP16 4096@80 MS/s + host CRC roundtrip | erfüllt (Phase 2) |
| 6 | Claims/Evidence updated; index regenerated | erfüllt |
| 7 | No fake IQ / no HTTP bulk IQ | erfüllt |

## Phase 2 Ergebnis (PASS)

- EspSdrCaptureAdapter (esp-sdr@`3ab3b65` dump+pack_iq8)
- 4096 & 16380 CAP16 CRC-valid on `.88`
- Host UART roundtrip (`cap16_host.py`)
- Claims **C-IQMOD-002…004**, **012–014** → FACT

## Phase 3 Ergebnis (PASS)

- IQCAP v1 host container with bit-exact CAP16 payload preservation
- deterministic Python host prototype for stats + FFT + PNG artefacts
- time-domain, complex scatter, relative spectrum, burst waterfall
- synthetic +10 MHz tone recovered at expected FFT peak
- Claims **C-IQMOD-015…018** → FACT

## Phase 4 Ergebnis (PASS, with UNKNOWNs)

- Host IQ quality characterization (`tools/iq_quality.py`); **no firmware CAP16 change**
- Synthetic frequency/amplitude matrix **11/11 PASS**
- Real A/B/C + Phase-2 stability set: DC / I/Q imbalance / ±f / burst waterfall
- Controlled RF reference tone + SA compare → **UNKNOWN** (not run)
- Remote TCP capture + ESP analysis-display feedback → design only
- Claims **C-IQMOD-019…022, 025** FACT; **023–024** UNKNOWN; **026** INFERENCE; **027** HYPOTHESIS
- Product: `docs/PHASE4-IQ-QUALITY.md`, `docs/evidence/phase4/`

## Phase 5 Ergebnis (PASS, RF UNKNOWN)

- FW **0.3.0**: IQTX TCP remote CAP16 (dump/pack path unchanged)
- Remote gates PASS: ping, 10× sequence, bit-identity, HTTP→LAST, waterfall
- Controlled RF generator/SA → still **UNKNOWN**
- Display return path design-only (prefer compact bins)
- Claims **C-IQMOD-028…031, 034** FACT; **032–033** UNKNOWN; **035** HYPOTHESIS
- Product: `docs/PHASE5-RF-REMOTE.md`, `docs/IQTX-TRANSPORT.md`, `docs/evidence/phase5/`

## Phase 6 Ergebnis (PASS with limits)

- External classic-ESP32 SoftAP → `.88` CAP16/IQTX ON/OFF energy correlation **PASS**
- No second S3 → Polar/Tone/Raw-IQ TX claims **not** elevated (A-2026-123 still HYPOTHESIS)
- Absolute LO / dBm / CW tone peak lock → **UNKNOWN** / not achieved
- Claims **C-IQMOD-036…037** FACT; **038** INFERENCE; **039–040** UNKNOWN
- Product: `docs/PHASE6-RF-LOOPBACK.md`, `docs/evidence/phase6/`, `lab/softap-rf-source/`

## Lab instrument pin (post-Phase 6)

- Product FW advanced to **0.3.1** (Phase-5/6 remote IQTX evidence remains historically pinned at **0.3.0**)
- **0.3.1** adds `IQ WIFICH` STA channel readout for EXTERNAL_RF WLAN anchors
- Deep RX / Zigbee-capture evidence continues under **A-2026-134** (through Phase 2F; `SLZB_CH11_RF` still NOT_PROVEN)
- Host analyzer / known-waveform characterization: **A-2026-126…133** (product Phases 14–17B)
- Product SoT: `ESP32.esp-iq` HEAD; bins `iq.0.3.1.esp32s3.bin`
