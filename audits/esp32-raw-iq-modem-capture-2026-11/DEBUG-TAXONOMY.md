# Debug taxonomy — do not conflate

```yaml
audit: esp32-raw-iq-modem-capture-2026-11
status: active
```

| Concept | What it is | In ESP-SDR scope? | Status |
|---------|------------|-------------------|--------|
| CPU / JTAG / GDB debugging | Halt cores, breakpoints, OpenOCD | **No** — orthogonal | `REJECTED` as synonym for dump path (`EVID-IQ-2026-11-29-REJ-JTAG`) |
| Wi‑Fi / BT **stack** debugging | Logs, HCI traces, `esp_log`, BlueDroid/NimBLE probes | **No** — higher layer | n/a |
| Modem-internal **test/debug block** | On-chip hardware that can record internal signals into SRAM | **Yes** — ESPARGOS „dump engine“ | `FACT` name-in-repo (`EVID-IQ-2026-11-29-001`) |
| RF / baseband **capture** | Recording of receiver-side samples/signals | **Yes** | subset of dump engine |
| **Raw I/Q capture** | Lane select = I/Q outputs (values 0..3 per ESPARGOS) | **Yes** — primary use | `FACT` for selection values used in code; other lanes `UNKNOWN` |

## ESPARGOS naming (primary)

| Term | Where | Meaning (as stated by project) |
|------|-------|--------------------------------|
| dump engine | `docs/how-it-works.md` | Small undocumented debug block copying baseband samples → SRAM |
| dump control / lane select / SRAM owner | same + `receiver.c` | Register roles (ESPARGOS labels, not Espressif TRM names) |
| ring / circular mode | `ring_capture.c`, docs | Continuous bank-rotating capture |
| SPEC / IQS / CAP* | protocol | Host-visible modes |

## Author hypothesis (must stay HYPOTHESIS until independently verified)

> Espressif uses the block in factory RF testing (`librftest.a` / `adctrig`).

→ Claim `C-IQ-007` / `EVID-IQ-2026-11-29-003`. Independent IDF-blob audit = `EVID-IQ-2026-11-29-LIBRF` still `UNKNOWN`.
