# GAPS — real research holes (post-inventory)

1. **Etch completeness vs BCA prose** — 68 Kit symbols; BCA narrates ~25. Need field priority, not more desk text.
2. **combinedAction** — Documented setData+ACK; F20 not proven end-to-end with DESCRIPTION-resolved `targetModel`.
3. **HMI event 11 VISIBLE** — Documented; not used as gating signal in F20 missions yet.
4. **State 18 / model 570** — DESCRIPTION-FACT bound; list IMAGEDATA visibility on F20 **UNKNOWN**.
5. **Fullscreen / stream** — No BCA chapter; TERMINALUI properties + IMAGEDATA — wire partial (A-2026-188), sustained FPS **UNKNOWN**.
6. **Instrument cluster** — EntIC models + event 7 correlation — desk only (A-2026-195).
7. **Known Apps** — Digest table not machine-linked to live SAS on lab phone.
8. **Map / navigation** — Full `map_*` + linkAction navigate — **no F20 test** (safety: no driving triggers).
9. **AV dual-plane** — Control vs A2DP — OPEN (A-2026-192/193).
10. **CDS** — Documented subscribe pattern MEASURED for subset; full property catalog vs BCA/community keys unmapped.
11. **rhmi_triggerHMIEvent vs rhmi_triggerEvent** — Naming in BCA vs Kit — resolve with capture.
12. **CarAPI / ContentProvider** — Undocumented on F20 lab path.

Capability map must not auto-promote these to **MEASURED**; use `RESEARCH_CANDIDATE` / `UNKNOWN` only.