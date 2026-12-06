# Evidence

| ID | Record | Status |
|----|--------|--------|
| EVID-171-RUN | ESP32.esp-capability `docs/evidence/2026-12-06-802154-phy-debug/` | 2026-12-06. `.89` restored to esp-iq 0.3.8. `.88` stayed esp-iq 0.3.4. The SLZB-06 was not switched to Inter-PAN. |

The reference is IEEE 802.15 document 15-05-0101-00-004b Table 21, plus the ACK FCS example printed by Microchip and by the AT86RF231 datasheet. The generator comparison is `generator-comparison/matrix.md`. The new windows are `rx-captures/`. The label-2425 band split is `analysis/label2425.json`.
