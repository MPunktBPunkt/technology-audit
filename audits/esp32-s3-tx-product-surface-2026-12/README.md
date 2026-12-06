# A-2026-176 — IQ10 playback is in esp-iq 0.4.0 and repeats the 1 MHz tone both ways

```yaml
id: esp32-s3-tx-product-surface-2026-12
audit_id: A-2026-176
title: esp-iq 0.4.0 plays a loaded IQ10 buffer on both S3 boards
project_id: esp32-esp-iq
started: 2026-12-06
ended: 2026-12-06
status: evidence
profile: lab-tool
environment: lab
standard_version: "0.7.2"
product_repo: ESP32.esp-iq
technologies:
  - esp32-s3-silicon
related_audits:
  - esp32-s3-tx-product-gate-2026-12
  - esp32-s3-rx-product-surface-2026-12
  - esp32-s3-ota-nco-txrx-2026-12
note: >
  Hardware check of the product contract drawn in A-2026-175.
  One image from esp-iq 333e114, firmware 0.4.0, on both boards.
  A-2026-121 through A-2026-175 were not edited. esp-capability
  was not changed. Absolute frequency, absolute power, and EIRP
  stay UNKNOWN. This is not an 802.15.4, BLE, WLAN, or Zigbee PHY.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Frage

Wiederholt die Produktfirmware 0.4.0 den schon belegten relativen 1-MHz-Ton, in beiden Richtungen, auf demselben Image?

## Drei Ebenen

| Ebene | Ergebnis |
|---|---|
| Capability proven | unverändert in A-2026-165. Dieser Lauf öffnet keine neue Modulationsfrage |
| Product interface implemented | esp-iq `333e114`, Firmware 0.4.0 |
| Hardware verification passed | `.88` und `.89`, dasselbe Image, beide Richtungen, siehe Evidence |

## Was jetzt Produktfunktion ist

Auf der bestehenden seriellen Fläche, nach `TX RADIO release`:

- `TX STATUS` mit Zustand, Eigner, Kanal-Label, Rate, geladenen Wörtern, `nco_clear=forced`, `freq_abs=UNKNOWN`, `power_dbm=UNKNOWN`
- `TX CONFIG` nur für Kanal 1..13 und Rate 40. Rate 80 antwortet `ERR bad_rate`
- `TX LOAD` für IQ10-Wörter mit der bestehenden CRC. Obere 12 Bits ungleich 0 werden abgelehnt
- `TX START` nur nach Release und nur mit geladenem Puffer. Vorher `ERR radio_busy` oder `ERR load`
- `TX STOP` beendet die Wiedergabe. Der Eigner bleibt `tx`, weil das Radio nicht an den Hub zurückgegeben wird

Die Wellenform entsteht auf dem Host. Amplitude 400 steht in den IQ-Wörtern. Es gibt kein Amplituden-, Frequenz- oder Leistungs-Kommando. `iq_tx_set_rf_mhz` wird nicht aufgerufen. NCO-clear bleibt an.

## Was nur Capability bleibt

Host-seitige BPSK-, QPSK- und 8-PSK-Puffer aus den früheren Läufen. Sie sind nicht in der Firmware. 16-QAM, RRC und ein kHz-Schritt im Puffer bleiben außerhalb, wie A-2026-175 sie ausgeschlossen hat.

## Was UNKNOWN bleibt

- absolute Trägerfrequenz, absolute TX-Leistung, EIRP
- Rate 80 auf diesem Image. Der Befehl lehnt sie ab. Gemessen wurde sie nicht
- Wiedergabe, während die Hub-STA verbunden bleibt. Dieser Lauf gibt das Radio vorher frei
- CAP16 auf demselben Chip während der Wiedergabe. Aufgenommen hat das andere Board
- dass eine Amplitudenzahl im Puffer eine Leistung ist

## Bewusst nicht dieser Lauf

802.15.4, Zigbee, BLE, WLAN, 64-QAM und höher, automatische Kalibrierung, ein zweites Image, eine `.89`-Sonderfirmware.

## RX

Vor der Wiedergabe lieferte jedes Board ein CRC-gültiges CAP16-Fenster `16380 / 6 / 2412`. Der RX-Dump wurde nicht umgebaut. Ein Capture auf dem sendenden Board im selben Boot ist nicht Teil dieses Laufs.
