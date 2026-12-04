# A-2026-138 — PHY/RF Runtime Access Boundary

Desk-Befund am 2026-12-04. esp-iq `main` ist `952ee6b`, Firmware im Source und auf `.89` ist 0.3.7. technology-audit `main` vor diesem Bericht ist `1e9792d` (A-2026-137). Es wurde kein Board geöffnet und kein Capture erzeugt. Ältere Läufe werden zitiert, nicht wiederholt.

## Executive Summary

Die Entscheidung ist **C**.

Die Tune-Symbole sind im Image 0.3.7 gebunden, und ein fester Satz regi2c-Bytes ist über die schon vorhandenen Befehle lesbar. Die funktionale Bedeutung dieser Bytes ist nicht als FACT geschlossen. PHY-Version, Kalibriermodus, CPU- und APB-Takt und ein NCO-Wort gibt der Normalbetrieb nicht aus, obwohl die Funktionen im Image liegen. Absolute RF-Frequenz und absolute RF-Leistung bleiben UNKNOWN.

Der nächste Schritt ist kein Produktcode. Ein zweiter `PLLHOLD` auf `.89` prüft, ob der nächste Offset-Tune wieder das DC-Bild hält. Eine einzelne Diagnosezeile kann danach `get_phy_version_str`, `esp_clk_cpu_freq` und `esp_clk_apb_freq` drucken. Beides ändert den CAP16-Pfad nicht. `.88` bleibt zu. Ein Spektrumanalysator ist noch nicht die fehlende Messung.

## Current Evidence

| Stand | Was gilt |
|---|---|
| `.88` | ESP32-S3 rev. 0.1, 8 MB, 2 MB PSRAM, Firmware 0.3.4, Hash aus A-2026-137. Hier nicht geöffnet. |
| `.89` | Dieselbe Hardwareklasse. Seit esp-iq `952ee6b` Firmware 0.3.7. Der Stand „0.3.6“ ist der Flash davor. |
| Source | `FW_VERSION` 0.3.7. Nicht mehr 0.3.6. |
| Stack | Arduino-ESP32 3.3.11, ESP-IDF 5.5.5, FreeRTOS-Header V10.5.1. Unverändert aus A-2026-137. Laufzeit-Tick und Laufzeit-CPU-Hz bleiben ungelesen. |
| Produktpfad | `CAP16` ruft `set_chanfreq` und druckt danach `RFBASE`. `set_rf_freq_offset` liegt nicht auf diesem Pfad. |
| Lab-Pfad | `PLLPROBE`, `PLLCAP`, `PLLHOLD`. `PLLHOLD` ist ein Tune und danach nur `dump_once`. |
| CAP20 | Im Produkt nicht implementiert. |
| Absoluter RF-Ausgang | UNKNOWN. |

Die Log-Namen `RFPLL_62`, `SIGMA_63`, `CKGEN_65` und `BBTOP_67` sind Etiketten des Sketch. Sie sind keine belegte Registerfunktion.

## Runtime Access Boundary

| Klasse | Bedeutung in diesem Bericht |
|---|---|
| ARCHIVE_PRESENT | `.a` liegt im SDK 3.3.11 |
| SYMBOL_REFERENCED | Ein Objekt der Link-Map nennt das Symbol |
| CODE_LINKED | Das definierende Objekt ist im 0.3.7-ELF |
| RUNTIME_EXECUTED | Ein Lauf zeigt, dass der Pfad gelaufen ist |
| RUNTIME_STATE_OBSERVED | Ein Wert wurde aus einem laufenden Chip gelesen |
| UNKNOWN | Keiner der oberen Schritte liegt vor |

Normalbetrieb heißt hier: Boot, WLAN, `/api/status`, `/api/iq/status`, `CAP16`. Die Lab-Befehle sind ein zweiter Kanal. Sie sind nicht der Produktpfad.

## PHY Inventory

Wrapper `libesp_phy.a`, sechs Member, fünf gebunden: `phy_init.c.obj`, `phy_init_data.c.obj`, `phy_common.c.obj`, `phy_override.c.obj`, `lib_printf.c.obj`. `btbb_init.c.obj` ist nicht in der Map.

Geschlossenes Blob `ld/libphy.a`, gebunden unter anderem: `phy_rfpll.o`, `phy_i2c.o`, `phy_rx_cal.o`, `phy_rx_gain.o`, `phy_tx_cal.o`, `phy_tx_gain.o`, `phy_track.o`, `phy_debug.o`, `phy_api.o`, `phy_analog_cal.o`.

| Archiv | Klasse | Laufzeit |
|---|---|---|
| `libesp_phy.a` | CODE_LINKED, fünf von sechs Objekten | `esp_phy_enable` ist gebunden. Ein Log, das den Aufruf zeigt, fehlt. WLAN-Betrieb auf beiden S3 in A-2026-137 ist INFERENCE, dass ein PHY-Enable gelaufen ist. |
| `ld/libphy.a` | CODE_LINKED, darunter `phy_rfpll.o` | Der Tune-Pfad ist auf `.89` gelaufen (`PLLHOLD`, ältere `PLLCAP`). |
| `libesp_wifi.a`, `libnet80211.a` | CODE_LINKED, viele Objekte | WLAN war in A-2026-137 oben. Welche Objekte dabei liefen, ist nicht einzeln belegt. |
| `libesp_coex.a`, `libcoexist.a` | CODE_LINKED | Ob der Koexistenz-Pfad bei den IQ-Dumps aktiv war, ist UNKNOWN. |
| `libbt.a`, `libbtdm_app.a` | CODE_LINKED, große Teile | Chip-Feature BT 5 (LE). Ob der Sketch den Host startet, bleibt UNKNOWN aus A-2026-137. |
| `libesp_hw_support.a`, `libesp_system.a`, `libfreertos.a` | CODE_LINKED | Boot und WLAN setzen sie voraus. CPU-Hz wurde nicht gelesen. |

`set_chanfreq` liegt in `ld/libphy.a(phy_rfpll.o)` bei `0x420c7db0`. Die call8-Kanten im 0.3.7-ELF:

```text
set_chanfreq
  -> chip_v7_set_chan
       -> set_channel_rfpll_freq
            -> set_rf_freq_offset
                 -> set_rfpll_freq
                      -> rfpll_set_freq
                      -> write_rfpll_sdm
                      -> restart_cal
                      -> wait_rfpll_cal_end
                      -> rfpll_cap_init_cal
```

Das ist der gebundene Aufrufgraph. Es ist keine neue Zerlegung des Rumpfes und keine Hertz-Formel. Die Trunkierung `W = trunc(f_Hz × 65536 / 30 MHz) − 32×65536` bleibt der Befund am 0.3.2-Blob aus dem PLL-Probe, nicht eine hier wiederholte Ableitung.

## Register Inventory

Gelesen wird nur, was der Sketch schon liest: `rom_chip_i2c_readReg` auf den Blöcken `0x62`, `0x63`, `0x65`, `0x67`, ausgewählte Indizes. Der Adressraum wird nicht gedumpt. `rom_chip_i2c_writeReg` schreibt im Lab-Pfad nur `0x65:0` Bit 4 auf 0, bevor der Offset-Pfad stimmt.

| Snapshot | Was vorhanden ist |
|---|---|
| S0 Boot vor PHY | UNKNOWN. Nicht gelesen. |
| S1 nach PHY-Enable | UNKNOWN. Kein Hook. |
| S2 nach WLAN-Start | HTTP-Status aus A-2026-137. Keine regi2c-Bytes. |
| S3 nach Kanal | `RFBASE` nach Produkt-`prepare_rx`. Ältere `PLLPROBE`/`PLLCAP`. |
| S4 nach RX-Capture | Dieselbe Zeile plus CAP16. `PLLHOLD` liest die Bytes nach jedem Dump, ohne neuen Tune. |
| S5 TX-Ton | Auf 0.3.7 nicht gefahren. `tune_rx` ruft `stop_tx_tone(1)`. Das NCO-TX-Image auf `.89` ist ersetzt. |
| S6 nach Offset | Kante vor und nach `set_rf_freq_offset(0, mhz, 0)` in den Lab-Befehlen. Das dritte Argument war 0. |
| S7 nach Kalibrierung | Kein eigener Snapshot. `rfpll_cap_init_cal` hängt im Aufrufgraphen von `set_rfpll_freq`. Der 512er-Durchlauf ist nicht abgetastet. |
| S8 nach PHY-Disable | UNKNOWN. |

## RFPLL Hypothesis Matrix

Luna-Angaben sind die Behauptung, nicht der Status. „Runtime“ verweist auf ältere Läufe, nicht auf eine neue Reihe.

| Feld | Behauptung | Quelle im 0.3.7-Image | Runtime, älter | Änderung bei Kanal / Offset, älter | Status |
|---|---|---|---|---|---|
| `0x63:3/4/5` | SDM-Frequenzwort | `write_rfpll_sdm` ist im Aufruf von `set_rfpll_freq`. Kein Beleg, dass der Store dieses Feld trifft. | `2437` las `313bbb`. `set_chanfreq(2405)` las `306666`. Offset-2405 las danach `302aaa`, einmal auch `000000`. | Das Wort wechselt mit dem Tune. `000000` ist ein Leerbild, kein Wort 0. | STRONG INFERENCE für „diese drei Bytes folgen dem Tune“. HYPOTHESIS für „das ist das RFPLL-Wort“. |
| `0x62:1` | VCO-Cap, Low-Byte | `rfpll_cap_init_cal`, `read_pll_cap`, `ram_write_pll_cap` sind gebunden. | Produkt 220 (`dc`), nach Offset 224 (`e0`). Im einen gehaltenen Tune blieb 224 auf allen acht Dumps. | Wechselt mit dem Offset-Aufruf, nicht zwischen den Dumps danach. | STRONG INFERENCE für „Byte hängt am Cap-Pfad des Tune“. HYPOTHESIS für „VCO-Kondensator“. Kein MHz-Maß. |
| `0x62:2[4]` | Cap-Bit 8 | Nicht als Feld im TRM. | Byte blieb `0x88`, Bit 4 gelöscht, während `0x62:1` von 220 auf 224 ging. | Keine beobachtete Änderung. | HYPOTHESIS. Nicht ausgeübt. |
| `0x62:7[1]` | Calibration done | `wait_rfpll_cal_end` ist gebunden. Der Vergleich mit diesem Bit ist nicht gezeigt. | Nach den gültigen Tunes war das Byte `0x03`, Bit 1 gesetzt. Ein Übergang 0 nach 1 ist nicht abgetastet. | Nicht getrennt beobachtet. | HYPOTHESIS. |
| `0x62:12[3:2]` | VCO-Fenster oder PLL-Lock | Kein TRM-Feld. | Auf den gültigen Zeilen 0. | Nicht als Wechsel gesehen. | REJECTED als Lock auf eine angeforderte Hertz-Zahl. HYPOTHESIS als Fensterkriterium des offenen Scanners. |
| `0x65:0[4]` | 5/6-Umschaltung | Der Sketch löscht das Bit auf dem Offset-Pfad. | Auf den gemessenen 2,4-GHz-Zeilen 0. | Kein Lauf mit gesetztem Bit. | FACT: der Lab-Pfad löscht das Bit. HYPOTHESIS: das Bit wählt 5/6. REJECTED als Erklärung der beobachteten Bandbreite. |
| `0x67:4/5` | RX-Filtercode | Nicht dem VCO-Cap zugeordnet. | Im 0.3.2-Probe beide Pfade `0x20`. | In diesem Probe unverändert. | HYPOTHESIS. Nicht neu gelesen. |

Ein Feld gilt hier nicht als identifiziert, solange die Spalte Status nicht FACT ist.

## Channel Experiment

Nicht ausgeführt. Die dreizehn Frequenzen werden nicht als neue Reihe ausgegeben.

| MHz | Stand aus älteren Läufen |
|---|---|
| 2405, Produkt | `set_chanfreq(2405)` liefert das 2412-Wort `306666`. Der zweite Hop im älteren Blob ist `rom_chan_to_freq`. `2405` ist kein Kanal 1 bis 14. |
| 2405, Offset-Pfad | `set_chanfreq(2412)` dann `set_rf_freq_offset(0, 2405, 0)`. Danach Modellwort `302aaa`, außer im Leerbild `000000`. |
| 2412 | Wort `306666`, Cap 220 auf dem Produktpfad. |
| 2437 | Ein Produktlauf, Firmware 0.3.2, Wort `313bbb`. Das ist die Trunkierung, ein Schritt unter der eSpDR-Rundung `313bbc`. |
| 2462 | Formel `321111`. Nicht zurückgelesen. |
| 2390, 2400, 2410, 2411, 2413, 2417, 2422, 2484, 2490 | UNKNOWN. Nicht gemessen. |

`rom_chan_to_freq` ist im 0.3.7-ELF als ROM-Symbol `0x400061d4` vorhanden. Der Rumpf wurde hier nicht neu gelesen. Eine Klemmregel „alles unter 2412 wird 2412“ ist damit nicht belegt.

CAP16-Peak ist eine digitale Lage im Dump. Er ist keine absolute RF-Frequenz.

## Frequency Offset Experiment

Die kHz-Liste 0, ±1, ±2, ±5 ist nicht gefahren. Jeder bisherige Lab-Aufruf übergibt als drittes Argument 0. Was sich ändert, ist die MHz-Zahl auf dem Off-Grid-Pfad, nicht ein kHz-Offset.

Im 0.3.7-ELF hat `set_rf_freq_offset` genau einen call8, nach `set_rfpll_freq`. In dieser Funktion ist kein Symbol mit dem Namen NCO. Ob im Inneren von `rfpll_set_freq` zusätzlich ein digitaler NCO liegt, ist UNKNOWN. Der ältere 0.3.2-Rumpf addiert `offset_khz` in denselben Zähler wie die MHz-Zahl. Das ist dort ein Befund, hier nicht wiederholt geprüft.

Der eine CW mit etwa 7 MHz Abstand bleibt die einzelne Aufnahme auf Firmware 0.3.2. Er ist kein belegter zweiter Bezugspunkt. Der gehaltene Tune auf 0.3.7 zeigt das nicht erneut.

## RX/TX Comparison

Auf 0.3.7 gibt es eine RX-Reihe und keine TX-Reihe. `tune_rx` schaltet den Ton aus (`stop_tx_tone(1)`) und den RX-PBus an. Ein Vergleich von TX-Idle, TX-Ton und NCO-Schritt gegen dieselben Bytes existiert auf diesem Image nicht. Das frühere NCO-TX auf `.89` ist ein anderes, ersetztes Image.

Damit ist UNKNOWN, ob TX und RX dieselben regi2c-Zustände benutzen.

## CAP16/CAP20 Comparison

CAP16 ist der Produkt- und Lab-Dump: 8+8 aus den oberen Bits der 10-Bit-Felder, auf der Leitung `I=int8`, `Q=-int8`. Rate-Code 6 ist 16 MS/s und nicht der Name des Formats.

CAP20 ist im Produktquelltext nicht vorhanden und kein Befehl von 0.3.7. Ein Vergleich von DC, RMS, Kovarianz und Peak zwischen CAP16 und CAP20 ist nicht möglich. Ob CAP20 zusätzliche Information trüge, bleibt UNKNOWN. Der bestehende Entscheid, es für die aktuelle Frage nicht zu portieren, bleibt.

Der eine gehaltene Offset-Tune, esp-iq `952ee6b`, ist der jüngste CAP16-Befund und wird hier nicht neu gemessen: sieben laute Dumps sind das DC-Bild, das obere Bild fehlt, Wort `302aaa` und Cap 224 bleiben über die acht Dumps gleich. Das sagt, dass dieser eine Tune ein Bild gehalten hat. Es sagt nicht, dass der nächste Tune dasselbe Bild wählt.

## Noise/Offset Results

Die Reihe ohne Antenne mit 100, 1000 und 10000 Blöcken ist nicht gelaufen. Sie wäre keine absolute Empfindlichkeit. Sie ist auch nicht der nächste Schritt: die offenen Punkte sind der zweite Tune und die ungelesene PHY-Version, nicht der Rauschboden.

## Capture Timing

Kein GPIO. Die acht Dumps des gehaltenen Tune melden `durationUs` 1027 bis 1029. Die Rechnung `16380 / 16e6` ist 1023,75 µs. Die Differenz ist die Warteschleife bis zum DONE-Bit, kein belegter Abtasttakt und keine RF-Bandbreite. Rate-Codes 0 und 1 (80 und 40 MS/s) sind im Befehl erlaubt und in dieser Frage nicht gemessen.

## .88 / .89 A/B Comparison

Nicht ausgeführt. `.88` wurde nicht geöffnet. Ein gleicher Capture auf 0.3.4 und 0.3.7 würde Firmware und das einzelne Board gleichzeitig wechseln, weil die beiden Images auf zwei Boards liegen. Der Link-Befund gilt für das 0.3.7-ELF. Dass `iq.0.3.4` dieselben `phy_rfpll.o`-Kanten hat, ist UNKNOWN, solange dessen ELF nicht daneben liegt. Der Hash von 0.3.4 bleibt der aus A-2026-137.

## Open UNKNOWNs

- Laufzeitwert von `phy_version_str` und `phy_get_rf_cal_version`.
- Ob der Boot `PHY_RF_CAL_FULL`, `PARTIAL` oder `NONE` gewählt hat. Die drei Namen stehen als Strings im Image. Der gewählte Modus nicht.
- `esp_clk_cpu_freq` und `esp_clk_apb_freq` zur Laufzeit. 240 MHz bleibt die Konfiguration.
- NVS-Kalibrierbytes. Keine `phy`-Partition, NVS nicht gelesen.
- Ob `0x63:3/4/5` der Store von `write_rfpll_sdm` ist.
- Ob `0x62:1` ein VCO-Code ist, und was `0x62:2[4]`, `0x62:7[1]` und `0x62:12[3:2]` bedeuten.
- Ob ein dritter Offset-Tune das obere Bild wählt. Zwei Tunes auf 0.3.7 haben das DC-Bild gehalten.
- kHz-Argument von `set_rf_freq_offset` ungleich 0.
- TX-Zustände auf diesem Image.
- CAP20.
- Absolute RF-Frequenz und absolute Leistung.
- Gleicher Test auf `.88`.

## Nachtrag, zweiter Tune

Ausgeführt am 2026-12-04, esp-iq `85fe77c`, ohne neue Firmware. `.88` blieb zu. Zweiter `PLLHOLD offset` auf `.89`, SoftAP Kanal 1 gehalten. Kante wieder `306666`/Cap 220 nach `302aaa`/Cap 224. Acht Dumps, sieben laut, alle das DC-Bild, keiner das obere Bild. Wort und Cap blieben innerhalb des Tune gleich. Zusammen mit `952ee6b` sind das zwei Tunes und vierzehn laute Dumps auf dem DC-Bild. Das ist kein Beweis, dass jeder weitere Tune das DC-Bild wählt. Eine LO-Frequenz ist es nicht.

## Next Experiments

1. Erledigt: der zweite `PLLHOLD` hält ebenfalls das DC-Bild. Bericht `PLLHOLD-2.md`.
2. Eine Diagnosezeile nach `state=ready`: `get_phy_version_str()`, `esp_clk_cpu_freq()`, `esp_clk_apb_freq()`. Kein Registerschreiben, kein neuer RF-Befehl, CAP16 unverändert.
3. Nicht als Nächstes: das 13-Punkte-Raster, CAP20, 10000 Rauschblöcke, GPIO-Timing, ein A/B mit `.88`, ein Spektrumanalysator.

Ein externes Messgerät wird fällig, wenn die Frage ausdrücklich die abgestrahlte Frequenz ist. Diese Frage ist offen und mit dem vorhandenen Dump nicht beantwortbar. Sie ist nicht der nächste Schritt. Offen vor ihr ist die Diagnosezeile mit PHY-Version und Takt.

## Frage, Ergebnis, Evidence, Confidence

| Frage | Ergebnis | Evidence | Confidence |
|---|---|---|---|
| PHY-Version zur Laufzeit auslesbar? | Symbol und BSS-Puffer sind gebunden. Der Sketch liest sie nicht. Wert UNKNOWN. | `EVID-138-LINK` | hoch für die Grenze, keine für den Wert |
| PHY-Flags auslesbar? | `phy_get_modem_flag` ist gebunden. Der Sketch ruft es nicht. | Link-Map | hoch für „nicht ausgegeben“ |
| RF-Register-Snapshot möglich? | Ja, der schon vorhandene Satz nach einem Tune. Nicht S0 bis S8. | ältere `RFBASE`/`PLLHOLD` | hoch für den vorhandenen Satz |
| RFPLL-Frequenzwort identifiziert? | Drei Bytes folgen dem Tune. Der Name bleibt Hypothese. | ältere Wörter plus `write_rfpll_sdm` im Graphen | mittel |
| VCO-Cap-Code identifiziert? | `0x62:1` folgt dem Offset-Aufruf. Die physikalische Deutung bleibt Hypothese. | ältere Kante 220 nach 224 | mittel |
| Kalibrierzustand beobachtbar? | Die drei Modus-Namen stehen im Image. Der gewählte Modus nicht. | Strings im ELF | hoch für „nicht beobachtet“ |
| NCO identifiziert? | `set_rf_freq_offset` ruft nur `set_rfpll_freq`. Ein NCO-Wort wird nicht gelesen. | call8 | hoch für den einen call8 |
| Kanal beeinflusst die Bytes? | Ja, in den älteren Punkten 2405, 2412 und 2437. Das Raster ist nicht gemessen. | PLL-Probe | hoch für diese drei Punkte |
| Offset beeinflusst die Bytes? | Der MHz-Offset-Pfad ja. Ein kHz-Offset ungleich 0 nein, weil nicht gefahren. | `PLLHOLD`, ältere Kante | hoch für die ausgeführte API |
| CAP16-Peak verschiebt sich reproduzierbar? | Innerhalb eines Tune ja. Zwei Tunes hielten das DC-Bild. Ein Wechsel auf das obere Bild ist in diesen beiden nicht aufgetreten. | `952ee6b`, `85fe77c` | hoch für diese zwei Tunes |
| CAP20 liefert Zusätzliches? | Auf diesem Image nicht prüfbar. | Quelltext und Link | hoch für „nicht vorhanden“ |
| Absolute RF-Frequenz bewiesen? | Nein. | keine externe Referenz | hoch |

## Abschluss

**C.** Register des vorhandenen Satzes sind zugänglich, der Aufrufgraph bis `write_rfpll_sdm` und `rfpll_cap_init_cal` ist im 0.3.7-Image gebunden, die Bedeutung der Felder und die PHY-Laufzeitwerte sind offen. A wäre zu viel: der Normalbetrieb gibt Version, Takt und Kalibriermodus nicht her. B ist als Desk-Hälfte dieses Berichts schon gelaufen und ist nicht mehr der blockierende Schritt. D, externe Hardware, beantwortet eine andere Frage als die, die jetzt offen ist.
