# ACM1 host fix + on-chip SPEC (Fall A)

```yaml
date: 2026-11-29
audit: A-2026-121
board: ESP32-S3 .88
```

## Host fix (Proxmox .108 / CT 100)

**Cause:** Unprivileged LXC `DebianCursor` (VMID 100) only had `dev2: /dev/ttyACM0`. Host already had `/dev/ttyACM1` (`cdc_acm` on `303a:1001`). Stale `dev3: /dev/bus/usb/002/043` + pending blocked `pct set`.

**Change (persistent):** `/etc/pve/lxc/100.conf`

- Removed stale USB bus `dev3` and `[pve:pending]`
- Added `dev6: path=/dev/ttyACM1,mode=0666,gid=20`
- Hot-created node in running CT mount ns (`NODE_OK`)

Backup: `/root/100.conf.bak.*` on host.

**No firmware change.**

## Phase 4 — ACM1 verify

| Check | Result |
|-------|--------|
| Open `/dev/ttyACM1` | PASS |
| `INFO` | `S3SDR 6 burst 16380` |
| `VERSION?` | `3ab3b65…` / `esp32s3` |
| `TRANSPORT?` | **`TRANSPORT USB 0`** |
| `SPECINFO?` | `continuous:true`, `transports:["USB"]` |
| ACM0 after | `INFO` still `S3SDR 6 burst 16380` |

## Phase 5 — on-chip SPEC ×2

| Run | Command | Start | Frames | CRC | SPECEND |
|-----|---------|-------|--------|-----|---------|
| r1 | `SPEC 1200 1 1 0 0 256` @ FREQ 2442 | `SPEC 256 80000000 12288 2442` | 1706 | 1706/1706 | status 0 |
| r2 | same @ FREQ 2412 | `SPEC 256 80000000 12288 2412` | 1706 | 1706/1706 | status 0 |

Artifacts: `analysis/spec_runs_usb.json`, `host-usb/SPEC-RESULT.json`, `captures/spec_USB_r*_frame0.bin`.

**Proven:** On-chip continuous SPEC over native USB yields CRC-valid `SPC1` frames on this S3 @ pin `3ab3b65`.  
**Not proven:** calibrated dBm, BT/Wi‑Fi decode, long-duration stability.
