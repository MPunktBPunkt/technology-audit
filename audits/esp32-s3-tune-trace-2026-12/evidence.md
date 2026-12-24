# Evidence — A-2026-139

| ID | What | Status | Where |
|----|------|--------|-------|
| `EVID-139-RUN` | Ein `PLLTRACE` auf `.89`, Firmware 0.3.8, SoftAP gehalten, `.88` nicht geöffnet | FACT / LAB | esp-iq `docs/evidence/phase18-a134-slzb-iq/rfpll-vco-calibration/plltrace.json` |
| `EVID-139-IQ` | Zwei CAP16, N=16380, Rate 6, CRC gegen zlib geprüft | FACT / LAB | `plltrace-cap0.bin`, `plltrace-cap1.bin`, derselbe Ordner |
| `EVID-139-ELF` | Disassembly von `write_rfpll_sdm` im 0.3.8-ELF, Konstanten 7, Register 3/4/5, 23 | FACT / FIRMWARE | ELF SHA-256 im Bericht |
| `EVID-139-PRIOR` | PLLHOLD-Bytes `306666`/220 und `302aaa`/224, alter CW-Abstand 6996093.75 Hz | FACT, früher | A-2026-138, esp-iq `PLLHOLD.md`, `BOUNDARY.md` |
