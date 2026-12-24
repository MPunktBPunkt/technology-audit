# A-2026-177 — The esp-iq product web chain drives RX and TX on both boards

```yaml
id: esp32-s3-web-ui-integration-2026-12
audit_id: A-2026-177
title: esp-iq 0.4.0 product web chain drives RX and TX on both S3 boards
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
  - esp32-s3-tx-product-surface-2026-12
  - esp32-s3-tx-product-gate-2026-12
  - esp32-s3-rx-product-surface-2026-12
note: >
  Product web integration of host/analyzer-web at esp-iq 0941caa
  against the already flashed firmware 0.4.0. The calls are the HTTP
  routes the page buttons use. A browser click was not performed.
  Loopback stays unwired. Absolute RF, power, and EIRP stay UNKNOWN.
  A-2026-121 through A-2026-176 were not edited. esp-capability was
  not changed.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Frage

Bedient die Produkt-Webkette von esp-iq 0.4.0 RX und TX auf `.88` und `.89`, ohne eine absolute Frequenz, eine Leistung oder eine PHY zu behaupten?

## Drei Ebenen

| Ebene | Ergebnis |
|---|---|
| Capability proven | unverändert. Dieser Lauf misst keinen neuen Ton und keine absolute Frequenz |
| Product interface implemented | Host `0941caa` über der Firmware 0.4.0 aus `333e114` |
| Hardware verification passed | Beide Boards, dieselbe serielle Produktkette, siehe Evidence |

## Was dieser Lauf gezeigt hat

Die Seite spricht die Firmware nur über eine serielle Session. Der erste Zugriff auf ein Gerät bootet es. Ein zweiter Befehl auf demselben Gerät öffnet den Port nicht neu. Ein Wechsel des Ports schließt die alte Session und bootet das andere Gerät.

Auf beiden Boards: `TX STATUS`, `TX CONFIG` 1/40, Load, `ERR radio_busy` vor Release, Release, Start, Stop. `.88` lud den Host-Ton 2560 Wörter, CRC `96d8d611`. `.89` lud eine IQ10-Datei mit 512 Wörtern, CRC `2b4d0da3`. Nach Close und neuem Boot lieferte jedes Board ein CAP16-Fenster 16380 / 16 MS/s / Label 2412. Absolute RF in der Analyse bleibt `unknown`.

## Was UNKNOWN bleibt

- Loopback. Die Seite ist ein Placeholder. Run ist abgeschaltet. Dieser Lauf hat ihn nicht gestartet.
- Ein Klick im Browser. Geprüft wurde die HTTP-Kette, die diese Knöpfe aufrufen, plus der HTML-Text der Seite.
- MAC und Image-SHA. Die Produktzeile liefert sie nicht. Die Ansicht sagt das und setzt keinen früheren Hash ein.
- CAP16 auf demselben Chip während der Wiedergabe. Nach Stop und Close wurde neu gebootet und dann empfangen.
- Ob der mDNS-Name eine geprüfte MAC ist. Er wird so gezeigt, wie die Bootzeile ihn druckt.

## Bewusst nicht dieser Lauf

Zwei-Board-Loopback, neue Wellenformen, absolute Frequenz, dBm, EIRP, eine PHY, Registerzugriffe, eine Firmwareänderung.
