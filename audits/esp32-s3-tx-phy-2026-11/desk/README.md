# Desk clones (local only)

Regenerate from pins in the campaign README `upstream_pins:`.

```bash
# from repo root
DIR=audits/esp32-s3-tx-phy-2026-11/desk
git clone --depth 1 https://github.com/jochenhammes/esp32-sdr-trx.git "$DIR/esp32-sdr-trx"
git -C "$DIR/esp32-sdr-trx" fetch --depth 1 origin research/iq-tx
git -C "$DIR/esp32-sdr-trx" checkout -B research/iq-tx FETCH_HEAD
git clone --depth 1 https://github.com/lozaning/ESP32SDR.git "$DIR/ESP32SDR"
git clone --depth 1 https://github.com/mb6611/esp32-d8tx.git "$DIR/esp32-d8tx"
git clone --depth 1 https://github.com/Falconier/ESPtransceiver.git "$DIR/ESPtransceiver"
git clone --depth 1 https://github.com/whstudio123/esp32-iq-tx.git "$DIR/esp32-iq-tx"
```

Directory is gitignored except this README (if tracked). Clones are not SoT.
