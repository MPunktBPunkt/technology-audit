# A-2026-133 Addendum — Frequency-limit verification vs audit SoT

Date: 2026-11-30  
Parent: A-2026-133  
Product: `docs/evidence/phase17b/tx-rf-coverage/AUDIT-FREQ-LIMITS-VERIFY.md`

## Cross-check result

| Layer | Audit FACT | Lab cross-check |
|-------|------------|-----------------|
| Trusted BB | ±5 MHz (A-127) | unchanged |
| BB detectable / DAC Nyquist | ≈±15 / ±20 @ 40 MS/s (17B addendum) | confirmed; **not** RF carrier limit |
| Programmable TX labels | Wi-Fi 2412–2472 CH1–13 | confirmed as API/labels |
| Absolute RF 1800–2500 | not FACT anywhere | remains **UNKNOWN** |
| Abs Hz / dBm | UNKNOWN / REJECTED | unchanged |
| RTL PLL | fail &lt;~2418 (prior addendum) | refined islands; settle ≠ cure for hard PLL holes |

## Non-elevation

Does **not** elevate „TX covers 1800–2500 MHz“ to FACT. Independent RTL (or other) peak proof still required per coverage campaign.
