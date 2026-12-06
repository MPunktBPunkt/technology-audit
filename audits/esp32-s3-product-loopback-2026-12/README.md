# A-2026-178 — The product web chain runs both loopback directions

```yaml
id: esp32-s3-product-loopback-2026-12
audit_id: A-2026-178
title: esp-iq product web loopback captures CAP16 while the other board plays the IQ10 tone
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
  - esp32-s3-web-ui-integration-2026-12
  - esp32-s3-tx-product-surface-2026-12
  - esp32-s3-ota-nco-txrx-2026-12
  - esp32-s3-ota-iq-mod-2026-12
  - esp32-s3-ota-iq-phy-2026-12
note: >
  Product loopback through host/analyzer-web at esp-iq 959c0bf,
  firmware 0.4.0 already on the boards. Both ports stay open for one
  direction. The baseband peak is the strongest FFT bin of the CAP16
  samples. Absolute RF, dBm, EIRP, and PHY are not claimed.
  A-2026-121 through A-2026-177 were not edited. The retrieval bundle
  was not regenerated. esp-capability was not changed.
```

Claims: [claims.yaml](claims.yaml). Evidence: [evidence.md](evidence.md).

## Frage

Kann die Produkt-Webkette einen kurzen Zwei-Board-Lauf in beide Richtungen ausführen und den Baseband-Peak aus dem empfangenen CAP16 zeichnen, ohne daraus eine absolute Frequenz, eine Leistung oder eine PHY zu machen?

## Drei Ebenen

| Ebene | Ergebnis |
|---|---|
| Capability proven | unverändert. Die relative OTA-Fähigkeit steht in A-2026-165, A-2026-166, A-2026-167 und A-2026-176 |
| Product interface executed | Host `959c0bf`. Eine Richtung pro Aufruf. Beide Ports bleiben offen, bis das Capture zurück ist |
| Hardware verification passed | Beide Richtungen, CRC-gültige CAP16-Fenster, Peak aus dem FFT der Samples |

## Was dieser Lauf gezeigt hat

`.89` sendet den bekannten IQ10-Ton, `.88` nimmt CAP16 auf. Danach umgekehrt. Der Peak ist der stärkste FFT-Bin mit `|f| >= 200 kHz`, nicht der 1-MHz-Wert aus der TX-Konfiguration. Eine Richtung lag auf 998046.875 Hz, die andere auf 1000000 Hz. Der Bin-Abstand ist 1953.125 Hz.

TX wurde danach gestoppt. Ein Abbruch vor dem Start lieferte kein Capture und kein PASS.

## Was UNKNOWN bleibt

- Ein Klick im Browser. Die HTTP-Antwort enthält die Reihen, die die Seite zeichnet.
- Eine absichtlich beschädigte CRC und ein Lauf ohne Ton. Die Bewertung dafür ist im Host geprüft, nicht auf der Leitung erzwungen.
- Absolute RF, dBm, EIRP, PHY.

## Bewusst nicht dieser Lauf

Neue Modulation, ein Frequenz-Sweep, PLL- oder AGC-Änderungen, eine Firmwareänderung, eine Änderung an esp-capability.
