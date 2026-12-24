# TX-Level Scorecard

```yaml
audit: esp32-s3-tx-phy-2026-11
updated: 2026-11-29
```

| Level | Definition | Status |
|-------|------------|--------|
| **1** | S3 → RF carrier (any proven TX contract) | offen |
| **2** | S3 → definierte FSK / polar modulation | offen |
| **3** | S3 → arbitrary IQ playback (RF-correlated) | offen |
| **4** | arbitrary IQ → known modulation → RF | offen |
| **5** | S3 TX → RF → S3 RX → IQ → BLE PHY → CRC | offen |
| **6** | BLE packet → S3 TX → RF → S3 RX → same payload CRC | offen |

## Forschungsfrage (Endbild)

> Ist der ESP32-S3 lediglich ein Gerät mit einigen undokumentierten PHY-Testträgern, oder besitzt er tatsächlich einen nutzbaren, vom Host programmierbaren Raw-I/Q-Playback-Pfad, der sich mit dem bewiesenen RX-/PHY-Stack zu einem vollständigen RF-Testsystem verbinden lässt?

Antwort erst nach Level-Klassifikation + `C-TX-012`.

## Erwartete Ergebnisfälle

| Fall | Bedeutung |
|------|-----------|
| **A** | Raw-I/Q Playback bestätigt (mit Lab-Scope) |
| **B** | Playback existiert, aber nicht auf unserem S3 |
| **C** | Nur kurzer Research-Burst; continuous REJECTED |
| **D** | Repo-Claim falsch / anderer Mechanismus → Raw-I/Q TX REJECTED nach Evidence |
