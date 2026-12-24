# A-2026-175 — the proven TX path is a separate image; the product gap is playback inside esp-iq

```yaml
id: esp32-s3-tx-product-gate-2026-12
audit_id: A-2026-175
title: The proven IQ playback path is not in esp-iq 0.3.9; the product gap is that path without the lab overrides
project_id: esp32-esp-iq
started: 2026-12-06
ended: 2026-12-06
status: evidence
profile: planning
environment: desk
standard_version: "0.7.2"
product_repo: ESP32.esp-iq
technologies:
  - esp32-s3-silicon
related_audits:
  - esp32-s3-tx-phy-2026-11
  - esp32-tx-capability-2026-11
  - esp32-s3-ota-nco-txrx-2026-12
  - esp32-s3-ota-iq-mod-2026-12
  - esp32-s3-ota-iq-phy-2026-12
  - esp32-s3-rx-detection-threshold-2026-12
  - esp32-s3-802154-phy-tx-2026-12
  - esp32-s3-802154-phy-debug-2026-12
  - esp32-s3-trigger-qam-2026-12
  - esp32-s3-rx-product-gate-2026-12
  - esp32-s3-rx-product-surface-2026-12
note: >
  Desk reading of esp-iq ce7c225, technology-audit 6bce9fe, and
  esp-capability ae7d2cb. No flash, no new capture, no edit of
  A-2026-121 through A-2026-174. RX stays as productized in A-2026-174.
  Absolute RF frequency, absolute TX power, and EIRP stay UNKNOWN.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Frage

Welche belegte ESP32-S3-TX-Fähigkeit kann als Produktfunktion in esp-iq 0.3.9 aufgenommen werden, ohne den Labor-Harness zu kopieren?

## Ergebnis

**TX PRODUCT GATE: GO WITH SMALL FIXES**

Die belegte Funktion ist die Wiedergabe eines geladenen IQ10-Puffers auf dem NCO-clear-Pfad, geprüft über die Luft gegen CAP16 auf einem zweiten Board. Diese Funktion liegt nicht in Firmware 0.3.9. `IQTX` auf Port 8745 ist der RX-Transport, kein Sender.

Die Audit-Struktur von A-2026-173 und A-2026-174 reicht aus. Keine Schemaänderung.

| Schicht | Stand |
|---|---|
| Capability proven | A-2026-123, A-2026-128, A-2026-165 bis A-2026-167, mit den Grenzen aus A-2026-168, A-2026-170, A-2026-171 und A-2026-172 |
| Product interface | fehlt in `ce7c225` / Firmware 0.3.9 |
| Hardware verification | die OTA-Läufe gelten für das separate `nco_iq_tx`-Image, nicht für 0.3.9 |

## A. Bereits in esp-iq 0.3.9

Im Produktimage gibt es keinen TX-Playback-Pfad. Der serielle Dispatcher beantwortet `RX`/`IQ` Status, Config, Capture, Dump und Trigger. Eine unbekannte Zeile, also auch ein TX-Befehl, antwortet `ERR unknown`.

Vorhanden und nicht TX:

- CAP16, Pack, CRC, IQTX-Burst auf Port 8745
- Kanal-Label über `set_chanfreq`, mit `freq_abs=UNKNOWN`
- Host-FFT, RMS, Konstellation und Trigger auf einem fertigen RX-Fenster

Die README-Zeile „S3 Polar / Wi-Fi Tone / Raw-IQ TX = UNKNOWN (kein 2. S3)“ ist älter als A-2026-123. Sie beschreibt nicht den Code von 0.3.9.

## B. Bewiesen und produktisierbar

Nur der Playback-Kern, und nur mit den Grenzen unten:

- IQ10-Wörter, I in Bits 9:0, Q in Bits 19:10, obere 12 Bits 0
- Länge 256 bis 16128, Vielfaches von 256
- konfigurierte Rate 40 MS/s, die Rate der Läufe A-2026-165 bis A-2026-172
- WLAN-Kanal 1 bis 13 als Label. Die Bibliothek rechnet `2412 + 5 * (Kanal - 1)` und übergibt das an `set_chanfreq`. Das ist kein gemessener Träger.
- `START` wiederholt denselben SRAM-Puffer, `STOP` beendet ihn
- NCO-clear bleibt an. A-2026-123 `C-TX-014` belegt, dass der Pfad ohne dieses Bit nur trägerartig koppelt.
- Relative OTA-Kopplung auf einem zweiten Board: 1 MHz und 2 MHz im IQ-Puffer, je 4 von 4 Spektren in A-2026-165. Rechteck-BPSK und QPSK unter den dort genannten Bedingungen. 8-PSK hat in A-2026-166 acht belegte Phasen; ein Fenster hatte SER 14/96.

Die Wellenform entsteht auf dem Host. Die erste Produktfläche lädt den Puffer. Sie enthält keinen Modulator.

## C. Bewiesen, aber Labor

Klassifikation des vorhandenen Codes:

| Pfad | Klasse | Grund |
|---|---|---|
| `iq_tx_load`, `iq_tx_start_loop`, `iq_tx_stop`, `iq_tx_set_channel`, `iq_tx_set_sample_rate` | B | Belegter Kern, aber IDF-Bibliothek im Audit-Desk, nicht im Produkt |
| `lab/nco_iq_tx_idf` UART-Harness | B | Eigenes Image, 2 Mbaud, ersetzt die Produktfirmware |
| `FREQ` und `iq_tx_set_rf_mhz` | D | `set_chanfreq`-Override. Absolute Hertz sind UNKNOWN |
| `PEEKNCO`, NCO als Nutzer-Schalter | C | Registerdump und der ausgeschaltete Pfad sind nicht das Produkt |
| Host-Generatoren für BPSK, QPSK, 8-PSK | B | Belegt als Host-Puffer, nicht als Firmware-Feature |
| 16-QAM, RRC, kHz-Schritt im Puffer, Amplitudenzahl | C | Einzelne Fenster, nicht stabil genug für einen Produkt-Helfer |
| Wi-Fi-Tone, Polar, ESP32SDR/TXDMA | E | Anderer Mechanismus. Polar ist REJECTED. TXDMA zeigte keine IQ-Seitenbänder |
| 802.15.4-, BLE-, WLAN- und Zigbee-Sender | E | PHY-Konformität ist nicht der belegte Vertrag |

`esp-capability` 0.17.4 implementiert diesen TX-Pfad nicht. Die Matrix dort markiert `TX.TONE` und `TX.IQ` als NOT_TESTED.

## D. Nicht als Produktfeature

- absolute RF-Frequenz, absolute TX-Leistung, EIRP: UNKNOWN
- 3 MHz: im gezählten Lauf von A-2026-165 nur 1 von 4 Spektren, plus ein früherer Einzelpeak. Nicht dieselbe Wiederholung wie 1 und 2 MHz
- 16-QAM: A-2026-166 zwei Fenster mit belegtem Gitter und Clipping der Außenpunkte; A-2026-167 wiederholt die Fehlerrate nicht; A-2026-172 ein sauberes von fünf Payload-Fenstern
- RRC: Alpha 0.35 hat nicht eingerastet. Alpha 0.50 ist ein Fensterbefund, keine Filter-Spezifikation
- Trägeroffset: die kHz-Schritte sind Pufferfrequenzen, nicht ein gemessener RF-CFO
- Amplitudenskala: die Zahl ändert die IQ-Wörter. A-2026-168 zeigt, dass die CAP16-Pegel dadurch nicht geordnet werden. `rf_backoff_qdb` ist im Header ausdrücklich nicht dBm
- 64-QAM: nicht gesendet. Der Loader endet bei 16128 Wörtern
- 802.15.4: die digitalen Bytes treffen die Tabelle. Der SLZB-06 lieferte keinen Frame, und ein 2-MHz-Label-Schritt verschob das Spektrum nicht um 2 MHz
- BLE als Sender: ein kontrollierter GFSK-Puffer wurde demoduliert, der Einzelschuss war oft leer, und ein Produkt-BLE-Sender ist daraus nicht geworden
- Dauerstream neuer Samples: REJECTED
- Hardware-Periodic: auf dem S3 nicht vorhanden
- Gleichzeitiges CAP16 und Playback auf einem Chip: nicht der belegte Weg
- Playback, während die Hub-STA verbunden bleibt: nicht gemessen. Die Bibliothek sagt, ein Aufrufer besitzt das Radio

## E. Kleinster TX-Vertrag

Dieselbe serielle Fläche wie RX. Kein zweiter Port, kein zweites Image, keine `.89`-Weiche.

```text
TX STATUS
TX CONFIG <channel 1..13> <rate_msps>
TX LOAD <n> <crc32>
TX START
TX STOP
```

`TX CONFIG` akzeptiert als Rate nur 40. Andere Raten, auch die Bibliotheksrate 80, werden abgelehnt, bis sie auf diesem Produktimage gemessen sind. Der Kanal ist ein WLAN-Label. Die Antwort enthält `freq_abs=UNKNOWN` und `power_dbm=UNKNOWN`.

`TX LOAD` übernimmt die vorhandene IQ10-Wortladung und die CRC. Keine zweite Codierung.

`TX START` ruft die vorhandene Schleife nur auf, wenn der Hub das Radio freigegeben hat. Sonst `ERR radio_busy`. Kein stilles Senden über der verbundenen STA. `TX STOP` gibt die Wiedergabe frei. Eine samplegenaue Dauer wird nicht versprochen.

`TX STATUS` zeigt nur Bekanntes: running, geladene Wörter, konfigurierte Rate, Kanal-Label, `freq_abs=UNKNOWN`, `power_dbm=UNKNOWN`, `nco_clear=forced`, `radio_owner`.

RX-Befehle bleiben. Solange Playback läuft, lehnt Capture mit einem expliziten Fehler ab. Dass beides gleichzeitig geht, wird nicht behauptet.

Nicht im Vertrag: `TX FREQ`, `TX POWER`, `TX TONE` als Wi-Fi-Tone, Modulation, RRC, PHY-Namen, Registerpeeks.

## F. Nächster Implementierungsschritt

Ein Commit in esp-iq. Die bestehende `iq_tx`-Bibliothek aus dem Audit-Desk an den vorhandenen Serial-Dispatcher hängen, mit den Ablehnungen aus Abschnitt E. NCO-clear fest an. `set_rf_mhz` nicht aufrufen. Kein zweites Firmware-Image und keine board-spezifische Weiche.

Die Versionsstufe dafür ist 0.4.0, nicht 0.3.10. Playback ist eine neue Produktfunktion. Der RX-Dump bleibt unverändert, deshalb kein Major.

Hardwareprüfung erst danach, und nur als Wiederholung des schon belegten Tons: kurzer Burst, Amplitude im bisherigen Laborbereich, 1 MHz im Puffer, Kanal-Label, zweites Board im RX-Modus derselben Firmware. Kein Protokolltest und kein neues Modulationsraster.

## Nicht geändert

A-2026-121 bis A-2026-174. esp-iq. esp-capability. Kein Flash.
