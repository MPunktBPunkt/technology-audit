# A-2026-179 — The product page fills a baseband spectrum from the CAP16 FFT

```yaml
id: esp32-s3-product-spectrum-2026-12
audit_id: A-2026-179
title: esp-iq product web draws the loopback spectrum from the received CAP16 FFT
project_id: esp32-esp-iq
started: 2026-12-07
ended: 2026-12-07
status: evidence
profile: lab-tool
environment: lab
standard_version: "0.7.2"
product_repo: ESP32.esp-iq
technologies:
  - esp32-s3-silicon
related_audits:
  - esp32-s3-product-loopback-2026-12
  - esp32-s3-web-ui-integration-2026-12
  - esp32-s3-tx-product-surface-2026-12
  - esp32-s3-ota-nco-txrx-2026-12
  - esp32-s3-ota-iq-mod-2026-12
  - esp32-s3-ota-iq-phy-2026-12
note: >
  Product spectrum at esp-iq a139b8a, firmware 0.4.0 already on the
  boards. The filled curve is every bin of the CAP16 FFT. The axis is
  baseband. Absolute RF, dBm, EIRP, and PHY are not claimed. A browser
  was not opened. A-2026-121 through A-2026-178 were not edited.
  esp-capability was not changed.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Frage

Zeichnet die Produktseite das Spektrum aus der FFT der empfangenen CAP16-Samples, auf einer Baseband-Achse, ohne daraus eine absolute Frequenz, eine Leistung oder eine PHY zu machen?

## Drei Ebenen

| Ebene | Ergebnis |
|---|---|
| Capability proven | unverändert. Die relative OTA-Fähigkeit steht in A-2026-165, A-2026-166, A-2026-167 und A-2026-176 |
| Product interface executed | Host `a139b8a`. Die Seite füllt die Kurve aus den 8192 FFT-Bins der Antwort von `POST /api/loopback/run` |
| Hardware verification passed | Beide Richtungen, CRC-gültige CAP16-Fenster, Peak ist ein Bin dieser FFT |

## Was dieser Lauf gezeigt hat

`.89` sendet den bekannten IQ10-Ton, `.88` nimmt CAP16 auf. Der Peak ist 1000000 Hz, FFT-Bin 512. Danach umgekehrt: der erste Versuch auf `.89` bekam keine Produktantwort und kein Spektrum. Der Wiederholungslauf misst 1003906.25 Hz, FFT-Bin 514. Das ist nicht der 1-MHz-Wert aus der TX-Konfiguration. Die Achse läuft von -8000000 Hz bis 7998046.875 Hz.

Ein Klick im Browser ist NOT_TESTED. Auf diesem Host ist kein Browser installiert.

## Was UNKNOWN bleibt

- Absolute RF, dBm, EIRP, PHY.
- Ob die gezeichnete Fläche im Browser sichtbar war. Die HTTP-Antwort enthält die Reihen, die die Seite füllt. Die PNG-Dateien sind Zeichnungen dieser Reihen, keine Screenshots.

## Bewusst nicht dieser Lauf

Neue Modulation, ein Frequenz-Sweep, PLL- oder AGC-Änderungen, eine Firmwareänderung, eine Änderung an esp-capability, eine absolute RF-Skala.
