# Follow-on ideas (aus espargos-espsdr)

```yaml
reuse_outcomes:
  reused: [rtl-sdr, hw-path-gate]
  new: [esp32-undoc-iq-rx]
  not_helped: []
```

| Idee | Baut auf | Kurz |
|------|----------|------|
| **Independent Raw-I/Q / dump-engine Lab** | `esp32-undoc-iq-rx` | CAP16 + on-chip SPEC on `.88` **PASS** (`C-IQ-008`, `C-IQ-011`) — CT100 needs `dev6: ttyACM1` |
| **Raw I/Q → BLE 1M PHY reuse (A-2026-122)** | A-2026-121 + bt-analyzer | Boundary: real RF→ADV AA FACT; CRC not proven; Phase 6B sync-sweep REJECTED — [`esp32-raw-iq-ble-phy-2026-11`](../../audits/esp32-raw-iq-ble-phy-2026-11/) |
| Matrix-Rescan bei esp-sdr Release | Sheet-Tabelle | C5/S31/H*-Zellen aktualisieren |
| Soapy vs rtl_tcp Bridge Vergleich | G7 | gleicher Dump, anderer Host-Contract |
| S31 Eth 40 MSa/s Lab | SoapyESPSDR | DC-Peak / Usability |
| Array-Kohärenz Desk | ESPARGOS One | nur wenn Hub-relevant |

TX aus Site-Claims bleibt `UNKNOWN` bis Public-Code.
