# A-2026-139 — Was ein einzelner Offset-Aufruf schreibt

Ein Lauf. `set_rf_freq_offset(0, 2405, 0)` schreibt die drei Bytes, die dieses Projekt `W` nennt, einmal auf `30 2a aa`, und es schreibt `0x62:1` dreizehnmal. Der letzte geschriebene Wert ist 224, und genau der steht danach in jedem Snapshot. Beide CAP16 dieses Holds haben den Peak bei −2 FFT-Bins. Die Abtastwerte sind nicht bitgleich. Ein 512-Schritte-Lauf ist in diesem Log nicht enthalten.

## 1. Experiment und Aufbau

Empfänger `.89`, `/dev/ttyACM1`, USB-Serial `54CE025095`, MAC `68:b6:b3:2b:c5:68`, ESP32-S3 Revision 0.1. Firmware `0.3.8`. ELF SHA-256 `7ce3dd3ede0a731be50c9eecb10ef8bac93dbf4e24b6f14be9f9384a8d80ec39`. App-Bin SHA-256 `b4cab3cc81c0202357b3b218e4ebd0a6cf675f5707af380f3658fe888c9d6997`.

SoftAP: Classic ESP32, `/dev/ttyUSB0`, USB-Serial `0258691B`, SSID `espiq-lab-tx`, Kanal 1, Beacon an, MAC `C8:C9:A3:CB:7B:09`. Der Port blieb bis nach dem Lauf offen. `.88` (`/dev/ttyACM0`, Serial `54CE026242`) wurde nicht geöffnet und nicht beschrieben.

Hostfenster des Skripts: `2026-12-04T12:10:29Z` bis `2026-12-04T12:10:41Z`. Die Funksequenz selbst dauert auf dem Gerät 180 ms. Die restliche Hostzeit ist die serielle Ausgabe. Die Zeiten in den Tabellen sind Mikrosekunden von `esp_timer` ab dem Zeitpunkt unmittelbar vor dem ersten Lesezugriff. Der Zeitstempel eines Snapshots ist der Beginn der Lesefolge, nicht ein gleichzeitiger Abgriff aller Bytes.

Das Öffnen von `/dev/ttyACM1` setzt die Platine zurück. S0 ist der erste Snapshot, nachdem `ESP-Hub v0.3.8` und `state=ready` da waren und dieser Befehl die PHY-Sperre hält. S0 liegt nicht vor der PHY-Initialisierung des WLAN-Starts.

Zwei beschriftete Schritte stehen zusätzlich in der Kette, weil der bisherige PLLHOLD-Pfad sie hat und die IQ-Aufnahme sonst nicht vergleichbar wäre. `S0B` löscht CKGEN `0x65` Host 1 Register 0 Bit 4, wenn es gesetzt ist. In diesem Lauf war das Bit schon 0, kein Byte hat sich geändert. `S7R` ist die RX-Freigabe nach dem Tune: `stop_tx_tone(1)`, PBUS, RX-Takt, 3 ms, `rom_rx_gain_force(0, 0)`. Weder `S0B` noch `S7R` ruft `set_chanfreq` oder `set_rf_freq_offset` auf. WLAN wird einmal nach S12 neu gestartet.

Capture-Parameter wie PLLHOLD: 16380 Samples, Rate-Code 6, Vertrag 16 MS/s, Hann, I = int8 des ersten Bytes, Q = −int8 des zweiten Bytes. Binbreite dieses Laufs: 16000000/16380 = 976.801 Hz. Die ältere CW-Binbreite 3906.25 Hz gilt für 4096 Samples und wird hier nur für den historischen Abstand benutzt.

Der Produktbefehl `CAP16` und `capture()` sind unverändert. Neu ist nur der Laborbefehl `PLLTRACE`.

## 2. Sequenz

| Schritt | Gerätezeit µs | Was passiert |
|---------|---------------|--------------|
| S0 | 13 | Snapshot, PHY-Sperre, noch kein Tune dieses Befehls |
| S0B | 114 | CKGEN-Bit bereits 0, Snapshot unverändert |
| S1 | 205 … 427 | `set_chanfreq(2412, 0)` einmal |
| S2 | 428 | Snapshot |
| S3 | 534 … 4470 | `set_rf_freq_offset(0, 2405, 0)` einmal, Log nur hier |
| S4 | 4476 | Snapshot, 6 µs nach der Rückkehr |
| S5 | 5471 | +1 ms nach der Rückkehr |
| S6 | 14473 | +10 ms |
| S7 | 84479 | +80 ms |
| S7R | 87598 | RX-Freigabe, dann Snapshot |
| S8 | zwischen S7R und S9 | CAP16, Dauer 1029 µs |
| S9 | 93823 | Snapshot |
| S10 | 173835 | +80 ms nach S9 |
| S11 | zwischen S10 und S12 | CAP16, Dauer 1029 µs |
| S12 | 180285 | Snapshot |

`set_chanfreq` und `set_rf_freq_offset` laufen kein zweites Mal. Zwischen S8 und S11 gibt es keinen WLAN-Neustart.

## 3. Firmware- und Repo-Stände

Der Auftrag nannte die eingefrorenen Stände esp-iq `952ee6b` und technology-audit `2f041bc`. Der Lauf steht auf deren Nachfolgern. `952ee6b` ist die Firmware 0.3.7 mit `PLLHOLD`. Danach liegt auf esp-iq nur der zweite PLLHOLD-Bericht. technology-audit `2f041bc` ist A-2026-138, der Nachfolger ergänzt den zweiten Tune. Der PHY-Blob, der `set_chanfreq` und `set_rf_freq_offset` enthält, ist derselbe Arduino-ESP32-3.3.11-`libphy`. Diese Firmware 0.3.8 hängt für die Dauer von S3 vier Funktionszeiger um und setzt sie danach zurück. Sie ändert den Produktpfad nicht.

## 4. Register-Snapshots

Gelesen auf Host 1, außer `0x67`, das auf Host 0 und Host 1 gelesen wurde. `W` ist die Aneinanderreihung `0x63:3`, `0x63:4`, `0x63:5`. Cap ist `0x62:1`, plus 256 wenn `0x62:2` Bit 4 gesetzt ist. Bit 4 war in jedem Snapshot 0, Cap ist also das niedrige Byte. Das sind Beobachtungsnamen, keine gemessene Frequenz und keine belegte Bauteilfunktion.

Bytes, die sich nie ändern: `0x62` = `a8, __, 88, 7f, 3f, __, 08, 03, 00, 02, f0, 48, 00` an den Stellen mit Unterstrich, `0x63:0=17`, `0x63:1=f3`, `0x63:2=00`, `0x65:0=63`, `0x67` Host 0 und Host 1 je `1f,1f`.

| Snap | µs | 0x62:1 | 0x62:5 | W | Cap |
|------|----|--------|--------|---|-----|
| S0 | 13 | ca | ca | 313bbb | 202 |
| S0B | 114 | ca | ca | 313bbb | 202 |
| S2 | 428 | dc | dc | 306666 | 220 |
| S4 | 4476 | e0 | e0 | 302aaa | 224 |
| S5 … S12 | 5471 … 180285 | e0 | e0 | 302aaa | 224 |

Vollständige Bytes an den drei Zuständen. S4 bis S12 sind untereinander gleich.

| Feld | S0 / S0B | S2 | S4 … S12 |
|------|----------|----|----------|
| 0x62:0 | a8 | a8 | a8 |
| 0x62:1 | ca | dc | e0 |
| 0x62:2 | 88 | 88 | 88 |
| 0x62:3 | 7f | 7f | 7f |
| 0x62:4 | 3f | 3f | 3f |
| 0x62:5 | ca | dc | e0 |
| 0x62:6 | 08 | 08 | 08 |
| 0x62:7 | 03 | 03 | 03 |
| 0x62:8 | 00 | 00 | 00 |
| 0x62:9 | 02 | 02 | 02 |
| 0x62:10 | f0 | f0 | f0 |
| 0x62:11 | 48 | 48 | 48 |
| 0x62:12 | 00 | 00 | 00 |
| 0x63:0 | 17 | 17 | 17 |
| 0x63:1 | f3 | f3 | f3 |
| 0x63:2 | 00 | 00 | 00 |
| 0x63:3 | 31 | 30 | 30 |
| 0x63:4 | 3b | 66 | 2a |
| 0x63:5 | bb | 66 | aa |
| 0x65:0 | 63 | 63 | 63 |
| 0x67:4/5 Host 0 | 1f,1f | 1f,1f | 1f,1f |
| 0x67:4/5 Host 1 | 1f,1f | 1f,1f | 1f,1f |

`306666` / Cap 220 und `302aaa` / Cap 224 treffen die bisherigen Beobachtungswerte für `set_chanfreq(2412)` und den folgenden Offset-Aufruf. `313bbb` / Cap 202 bei S0 trifft das Byte-Muster, das ein früherer Lauf nach einem 2437-Argument gesehen hat. Der WLAN-Kanal zu S0 wurde nicht gelesen. Daraus folgt keine Frequenz.

Markierte Felder, die der Offset-Aufruf im Snapshot nicht bewegt: `0x62:0`, `0x62:2`, `0x62:7`, `0x62:11`, `0x62:12`, `0x63:0`, `0x63:3`, `0x65:0`. `0x62:7` ist schon bei S0 `03`. Ein Übergang 0→1 liegt in diesem Lauf nicht.

## 5. Schreib- und Lese-Log von S3

Der Log hängt für die Dauer von S3 an vier Zeigern der PHY-Tabelle. Die Tabelle steht bei `0x3fcef3d8`. Die ersetzten Ziele sind `0x400357f8` (Offset `0x188`), `0x40035880` (`0x190`), `0x4003589c` (`0x194`) und `0x400358d8` (`0x198`), alle im ROM. 290 Aufrufe, alle gespeichert, keiner verworfen. Blöcke nur `0x62` und `0x63`.

Die aufgezeichnete Rücksprungadresse liegt im Log-Helfer, nicht in `libphy`. Der Aufrufer einzelner Stellen ist damit UNKNOWN. Sicher ist das Zeitfenster: die Zeiger waren nur von unmittelbar vor `set_rf_freq_offset` bis unmittelbar danach ersetzt.

`0x190` übergibt Block, Host, Register und einen Wert, und dieser Wert erscheint anschließend als gelesenes Byte. `0x198` übergibt ebenfalls vier Argumente, aber das vierte Argument ist nicht das Byte, das der folgende Lesezugriff auf demselben Register liefert. `0x188` ist ein Lesezugriff mit drei Argumenten, der Rückgabewert deckt sich mit dem Snapshot-Byte. `0x194` ist ein vierter-Argument-Lesezugriff; der Log enthält seine Rückgabe, nicht das vierte Argument. Für `0x62:7` liefert `0x188` durchgehend `0x03` und `0x194` durchgehend `0x00`. Das sind zwei verschiedene Rückgaben auf derselben Registernummer.

Öffnung, Gerätezeit ab S0:

| µs | Art | Block:Reg | Argument oder Rückgabe |
|----|-----|-----------|------------------------|
| 546 | 0x198 | 0x62:11 | Argument 0x06 |
| 564 | 0x188 | 0x62:11 | Rückgabe 0x48 |
| 570 | 0x190 | 0x62:11 | Wert 0x48 |
| 582 | 0x190 | 0x63:0 | Wert 0x07 |
| 590 | 0x190 | 0x63:3 | Wert 0x30 |
| 598 | 0x190 | 0x63:4 | Wert 0x2a |
| 604 | 0x190 | 0x63:5 | Wert 0xaa |
| 612 | 0x190 | 0x63:0 | Wert 0x17 |
| 620…682 | 0x198 / 0x188 / 0x190 | 0x62:0 | Argumente 0x06, 0x05, 0x05, 0x06; gelesen und geschrieben bleibt 0xa8 |

Danach, von 715 µs bis 3711 µs, 101 Paare: `0x188` liest `0x62:7` als `0x03`, `0x194` liest `0x62:7` als `0x00`. Kein Wechsel. Um 3777 µs liest `0x188` einmal `0x62:5` als `0xdc`, den Wert von S2.

Dann die Cap-Folge. Jeder Schritt schreibt `0x62:1` über `0x190`, ruft `0x198` mit Register 2 und Argument `0x04`, liest `0x62:2` als `0x88` und schreibt `0x88` über `0x190`. Nach den ersten zwölf Schritten wird `0x62:12` gelesen. Nach dem letzten Schreiben von 224 gibt es keine weitere Lesung von Register 12.

| Geschrieben auf 0x62:1 | Danach 0x62:12 |
|------------------------|----------------|
| 220 (0xdc) | 0x00 |
| 219 (0xdb) | 0x04 |
| 221 (0xdd) | 0x00 |
| 222 | 0x00 |
| 223 | 0x00 |
| 224 | 0x00 |
| 225 | 0x00 |
| 226 | 0x00 |
| 227 | 0x00 |
| 228 | 0x00 |
| 229 | 0x00 |
| 230 (0xe6) | 0x08 |
| 224 (0xe0) | keine Lesung |

`0x62` wird in diesem Aufruf mehrfach beschrieben. `0x62:11` wird angefasst, das gelesene Byte bleibt `0x48`, es war schon vor dem Aufruf `0x48`. Verschiedene Cap-Werte werden durchlaufen, dreizehn Schreibzugriffe, zwölf verschiedene Zahlen, alle zwischen 219 und 230. `0x62:12` wird zwischen den Schritten gelesen und nimmt `0x00`, `0x04` und `0x08` an. Am Ende steht ein einzelner Wert 224 in `0x62:1`, und S4 liest ihn. Eine Suche über 512 Werte ist in diesen vier Zeigern nicht sichtbar. Andere Blöcke als `0x62` und `0x63` kommen im Log nicht vor. Die Snapshots von `0x65` und `0x67` ändern sich ebenfalls nicht.

Im ELF 0.3.8 hat `write_rfpll_sdm` genau die Konstantenfolge 7, dann die drei Datenbytes auf Register 3, 4 und 5 von Block `0x63`, dann 23 auf Register 0. Der Log zeigt diese Folge einmal, mit den Bytes `30 2a aa` und danach `0x17`. Dass diese fünf Aufrufe diese Funktion sind, ist eine INFERENCE aus der Übereinstimmung, kein gespeicherter Programmzähler.

`0x62:5` läuft in den Snapshots mit `0x62:1` mit (ca, dann dc, dann e0). Im Log von S3 gibt es keinen Schreibzugriff auf Register 5. Der Mechanismus ist UNKNOWN.

## 6. NCO und digitaler Zustand

Eine lesbare API für NCO-Wort, NCO-Freigabe, NCO-Phase, NCO-Reset, Wiedergabe, digitales Filter und AGC-Gain ist in diesem Befehl nicht angebunden. Die Firmware hat dafür `UNKNOWN` ausgegeben. `S7R` hat `rom_rx_gain_force(0, 0)` aufgerufen. Der resultierende Gain wurde nicht zurückgelesen. Die bewachten RF-Bytes haben sich über `S7R` nicht geändert.

Was der Capture-Befehl selbst schreibt, ist ein Fakt des Befehls: Dump-Steuerung mit dem Done-Bit, Lane-Wort `0x000c2040`, SRAM-Eigentümer vor dem Dump gelesen als `0x00000000` und danach wiederhergestellt, Pufferadresse `0x3fcd0000`, Auslösung durch den Bit-19-Impuls der bestehenden Dump-Folge. Das ist keine Entdeckung eines verborgenen Mixer-Zustands.

## 7. CAP16

| | S8 | S11 |
|--|----|-----|
| Format | CAP16 | CAP16 |
| Samples | 16380 | 16380 |
| Rate-Code | 6 | 6 |
| Vertrag | 16 MS/s | 16 MS/s |
| Dauer | 1029 µs | 1029 µs |
| Done-Bit | 1 | 1 |
| Fehler | ok | ok |
| Rail | 0 | 0 |
| CRC | 32af4014 | f0b005bb |
| Host-CRC | gleich | gleich |
| Eigentümer davor | 0 | 0 |
| I-Mittel | −99.854 | −103.070 |
| Q-Mittel | 96.948 | 100.325 |
| I-RMS | 112.620 | 114.466 |
| Q-RMS | 109.075 | 110.877 |
| DC-Betrag | 139.175 | 143.835 |
| RMS | 156.782 | 159.362 |
| Peak | −1953.60 Hz | −1953.60 Hz |
| Peak in Bins | −2.000 | −2.000 |
| Peak-Betrag | 253611 | 250876 |
| Rauschboden | 436.5 | 475.5 |
| Leistung −2…+2 MHz | 0.989 | 0.989 |
| Leistung +4…+8 MHz | 0.003 | 0.004 |

Der Rauschboden ist der Median des FFT-Betrags ohne die zwei Nachbarbars um den Peak. Der Peak ist der der mittelwertbefreiten, mit Hann gefensterten Folge, dieselbe Vertragsrechnung wie PLLHOLD. Beide Aufnahmen liegen über dem früheren Signal-Schnitt und erfüllen die dortige DC-Klasse. Die obere Klasse (+4…+8 MHz mindestens 0.40 und −2…+2 MHz unter 0.20) ist nicht erfüllt.

16380/1029 µs liegt bei 15.9 MS/s. Das stützt den Rate-Code, es ist keine externe Taktmessung.

## 8. Zeitverlauf

Vor S1 stehen `W=313bbb` und Cap 202. `set_chanfreq(2412, 0)` dauert 222 µs und hinterlässt `306666` / 220. Der Offset-Aufruf dauert 3936 µs. In den ersten 150 µs davon werden die `W`-Bytes einmal geschrieben. Danach wird etwa 3 ms lang `0x62:7` gelesen, ohne dass sich die Rückgabe ändert. In den letzten 0.7 ms läuft die Cap-Folge von 220 bis 230 und zurück auf 224. Sechs Mikrosekunden nach der Rückkehr liest S4 `302aaa` / 224. Bei +1 ms, +10 ms, +80 ms, nach der RX-Freigabe, nach dem ersten CAP16, 80 ms später und nach dem zweiten CAP16 sind dieselben Bytes da.

Die zwei Peaks liegen 0 Bins auseinander. Der historische CW-Abstand war 6996093.75 Hz, das sind 1791 Bins zu 3906.25 Hz und 7162.3 Bins zu 976.801 Hz. Dieser Abstand kommt in diesem Hold nicht vor. Dieser Lauf wiederholt das Paar `set_chanfreq(2405)` gegen Offset nicht.

## 9. Klassifikation

**FACT.** Die Snapshot-Tabelle, die 290 Log-Zeilen, die dreizehn Cap-Schreibwerte, die zwölf Lesungen von `0x62:12`, die beiden CRC-gültigen CAP16, der gemeinsame Peak bei −2 Bins, die unveränderten Bytes von S4 bis S12, und dass nur die Blöcke `0x62` und `0x63` in diesem Log stehen.

**INFERENCE.** Die fünf Schreibzugriffe auf `0x63` mit den Konstanten 7 und 23 sind `write_rfpll_sdm`, weil das ELF diese Konstanten in genau dieser Funktion hat. Ein anderer Aufrufer mit denselben Konstanten ist nicht ausgeschlossen.

**HYPOTHESIS.** Die Folge auf `0x62:1` ist eine kurze Suche, die nach der Lesung `0x08` den Wert 224 noch einmal schreibt. Das passt zu diesem einen Lauf und ist damit keine belegte Regel. Cap als VCO-Kondensator bleibt eine Hypothese. `0x62:7` als Kalibrier-Ende bleibt eine Hypothese; in diesem Lauf wechselt das Byte nicht.

**UNKNOWN.** NCO, Filter, AGC-Rücklesung, der Aufrufer einzelner Log-Zeilen, der Weg von `0x62:5`, die Schreibfolge innerhalb von `set_chanfreq` (dieser Aufruf war nicht instrumentiert), die Ursache der wenigen Prozent Amplitudenänderung, der Kanal der Bytes bei S0, und die Quelle des alten Abstands von 6996093.75 Hz.

**REJECTED.** Für diesen Aufruf und diese vier Zeiger: ein 512-Schritte-Lauf über Cap-Werte. `0x62:12` als stabiles Lock-Bit, das nach dem Tune stehen bleibt: die Werte `0x04` und `0x08` sind nur zwischen den Schritten sichtbar, jeder Snapshot liest `0x00`. `0x302aaa` als gemessene 2405 MHz. Cap als belegte VCO-Kapazität. Die Bezeichnung des Abstands als exakt 7 MHz.

## 10. Schluss

`W` und Cap ändern sich während des Tune, und sie ändern sich, weil der Aufruf sie schreibt. Danach bleiben beide stehen, über zwei CAP16 und 80 ms hinweg. Das IQ-Bild ändert seine Peak-Lage in dieser Zeit nicht. Die Abtastwerte ändern sich in der Amplitude um wenige Prozent, bei gleichem Peak-Bin und gleicher DC-Klasse. Diese Amplitude bei ungelesenem AGC und laufendem Beacon erklärt keinen Frequenzversatz.

Damit ist der bewachte RF-Byte-Satz allein keine Erklärung für einen Peak, der sich um tausende Bins verschiebt, solange `W` und Cap gleich bleiben. In diesem Hold verschiebt sich der Peak nicht. Der alte Abstand von 1791 Bins zu 3906.25 Hz bleibt ein Vergleich zweier verschiedener Aufrufe und ist hier nicht erneut gemessen.

## 11. Nächster Schritt

Dieselbe Zeiger-Instrumentierung einmal um `set_chanfreq(2412, 0)` legen, ohne zweiten Offset und ohne Frequenzraster. Dieser Lauf zeigt den Byte-Wechsel dieses Aufrufs, seine Schreibfolge aber nicht. Erst der Vergleich sagt, ob die dreizehn Cap-Werte zum Offset-Aufruf gehören oder zu jedem Tune.

## Entscheidungsmatrix

| Beobachtung | Dieser Lauf | Konsequenz |
|-------------|-------------|------------|
| W ändert sich während des Tune | ja, `306666` → `302aaa`, einmal in `0x63:3/4/5` geschrieben | diese Bytes schreibt der Tune |
| Cap ändert sich während des Tune | ja, 13 Schreibzugriffe, Ende 224 | diesen Byte-Pfad schreibt der Tune; eine VCO-Deutung bleibt Hypothese |
| W und Cap stabil, IQ ändert sich | Peak-Bin stabil, Amplitude wenige Prozent, CRC verschieden | kein Frequenzversatz; Ursache der Amplitude UNKNOWN |
| W, Cap und Digitalzustand stabil, IQ ändert sich | NCO, Filter und AGC-Gain sind UNKNOWN | diese Zeile ist an diesem Lauf nicht entscheidbar |
| IQ bleibt stabil | Bildklasse und Peak-Bin bleiben über 80 ms | der frühere DC↔oberer-Rand-Wechsel liegt nicht in diesem Hold |
