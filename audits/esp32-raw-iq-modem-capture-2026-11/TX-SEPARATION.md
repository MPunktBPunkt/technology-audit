# TX separation (A/B/C/D)

```yaml
audit: esp32-raw-iq-modem-capture-2026-11
rule: Never mix categories in one claim.
```

| Cat | Meaning | Current status (2026-11-29) |
|-----|---------|------------------------------|
| **A — Public esp-sdr** | What official firmware implements | **RX-only** — `FACT` (`EVID-IQ-2026-11-29-TXA`) |
| **B — Claimed hardware capability** | ESPARGOS statements that TX is possible but withheld | `UNKNOWN` / withheld — not Implementierungs-FACT |
| **C — Experimental third-party** | Other repos (e.g. tone-TX siblings, polar TX sheets) | Track under their own audits/sheets; not this RX campaign |
| **D — Self-reproduced** | What *we* measured | empty — **out of scope for Phase 0–1 RX** |

Related existing KB TX sheets (do not fold in): `esp32-polar-phy-tx`, `esp32-wifi-tone-tx`, `esp32-apll-fm-tx`.
