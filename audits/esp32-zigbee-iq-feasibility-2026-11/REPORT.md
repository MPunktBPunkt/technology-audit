# A-2026-129 Report — IEEE 802.15.4 / Zigbee Feasibility

```yaml
audit_id: A-2026-129
status: PARTIAL
executed: YES
date: 2026-11-30
```

## Status

PARTIAL — Desk/software PHY TX path to IQ is feasible; RF PHY demonstration and Zigbee interoperability are **not** shown. No Zigbee DUT available.

## Scope

802.15.4 2.4 GHz O-QPSK half-sine DSSS feasibility vs ESP-IQ TX/RX.  
Non-scope: Zigbee NWK/APS stacks; Thread; regulatory.

## Existing Evidence

- A-128: programmable narrowband IQ burst TX class (FACT)
- A-127: trusted analysis span ±5 MHz (FACT)
- No prior 802.15.4 claims in repo

## New Evidence

- Software O-QPSK half-sine IQ10 generator (`lab/2026-11-30-phy/`)
- Feasibility table JSON
- Opportunistic RF HOLD of O-QPSK-like vector: **no** clean spectral PHY signature / no demod → not RF-demonstrated

## PHY table

| PHY-Baustein | ESP-IQ möglich | Evidence | Status |
|--------------|----------------|----------|--------|
| 2.4 GHz channel | Y | Wi-Fi channel tune | FACT |
| 4-bit symbols | Y SW | generator | FACT_software |
| 32-chip DSSS | Y SW | IEEE chip table in gen | FACT_software |
| O-QPSK | Y SW | generator | INFERENCE |
| half-sine | Y SW | sin pulse | INFERENCE |
| synchronization | ? | none implemented | UNKNOWN |
| RX demodulation | ? | no correlator | UNKNOWN |
| complete frame | ? | no PHR/PSDU | UNKNOWN |
| real Zigbee interoperability | ? | no DUT | UNKNOWN |

## Classification

- **PHY-feasible:** YES (software TX to IQ10; channel + BW OK)
- **PHY-demonstrated:** NO
- **Zigbee-demonstrated:** NO

## Claims

See `claims.yaml` (`C-ZB-*`).

## UNKNOWN / REJECTED

UNKNOWN: RF O-QPSK fidelity, RX sync/demod, Zigbee interop.  
REJECTED: “TX can → Zigbee can” as automatic FACT.

## Architecture Impact

Do **not** expose Zigbee decoder in Phase-14 Analyzer as a capability. Optional EXPERIMENTAL “802.15.4 research” only after RF PHY gates.

## Next Dependency

A-2026-130 Ambient BLE gap.
