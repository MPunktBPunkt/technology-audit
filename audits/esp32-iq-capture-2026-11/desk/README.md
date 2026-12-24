# Desk clones

```bash
DIR=audits/esp32-iq-capture-2026-11/desk
git clone --depth 1 https://github.com/ESPARGOS/esp-sdr.git "$DIR/esp-sdr"
git -C "$DIR/esp-sdr" fetch --depth 1 origin 3ab3b65bb62f2d9427ee33c2c3b627427e729294
git -C "$DIR/esp-sdr" checkout -B pin-3ab3b65 FETCH_HEAD
```
