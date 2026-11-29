# PHY-REUSE-ASSESSMENT — BLE 1M (A-2026-122)

Central question: **How much new software must we write?**

## Effort tiers (brief §14)

| Tier | Meaning | BLE 1M desk verdict |
|------|---------|---------------------|
| **A** Direct use | Drop-in on our files | **No** — no tool eats CAP16 `(I,-Q)` int8 today |
| **B** Adapter | Format/rate/meta bridge | **Yes** — required (normalizer → cf32/SigMF/GR file) |
| **C** Port DSP components | Lift demod from archived OOT | **Likely** — `gr-bluetooth` LE/`multi_block` |
| **D** Partial PHY | Own GFSK + AA; reuse CRC/whiten | **Contingent** if C blocked |
| **E** Full PHY rewrite | Everything | **Not justified yet** |

## Per-dimension scorecard

| Dimension | A direct | B adapter | C port gr-bt | D partial | E full |
|-----------|----------|-----------|--------------|-----------|--------|
| Aufwand | — | Low | Med–High (GR version) | Med | High |
| Tech risk | Format mismatch | Low | Archive/API drift | Sync/CFO bugs | Highest |
| Existing SW | none | SigMF/GR file | gr-bluetooth + libbtbb | libbtbb CRC/AA | none |
| License | — | meta | GPL-2.0 | GPL-2.0 if linking libbtbb | own |
| Wartbarkeit | — | High | Low (archived) | Medium | Own burden |
| Repro | — | High | Med | Med | Med |
| Sample rate need | — | preserve CAP fs | ≥~2 sps (code uses `d_samples_per_symbol`) | same | same |
| CPU/RAM | — | trivial | GR offline OK | small offline | — |
| Offline vs RT | — | Offline first | Offline file source | Offline | — |

## Recommended path (stop rules)

1. **Normalizer (B)** CAP16 → complex float + metadata (prefer SigMF or raw cf32 + sidecar).
2. **Synthetic BLE 1M** at known fs → validate candidate decoder **before** RF.
3. Try **gr-bluetooth LE** path offline (**C**); if GR port cost explodes, document gap then **D** (GFSK + feed **libbtbb** symbols).
4. Do **not** start **E**.
5. Do **not** use IQS/bridge ≤250 kS/s as BLE 1M input (**REJECTED**).
6. Prefer **16380 @ 16 MS/s CAP** over chasing continuous until snapshot PoC fails.

## Phase 5 outcome (2026-11-29)

| Decision | Result |
|----------|--------|
| C gr-bluetooth | **Blocked (H)** — no GNU Radio; not pursued further this phase |
| D minimal GFSK | **Implemented** — synthetic CRC PASS (A–D); negatives E PASS |
| libbtbb link | Deferred (cmake missing); packet CRC via Scapy-compatible Python |
| E full rewrite | Still **not** justified |

See [`SYNTHETIC-BLE-RESULT.md`](SYNTHETIC-BLE-RESULT.md).

## Licensing (desk)

| Component | License | Integration note |
|-----------|---------|------------------|
| libbtbb | GPL-2.0 | Dynamic link / separate process preferred for closed tools |
| gr-bluetooth | GPL-2.0 | Same; archived → vendor copy under audit `work/` |
| esp-sdr / bridge | check upstream | Capture side already in use |

Technical reuse first; no code landed into product trees in this phase.
