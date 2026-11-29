# Native USB ACM1 diagnosis (Follow-up A-2026-121)

```yaml
date: 2026-11-29
board: ESP32-S3 .88 MAC 68:b6:b3:29:33:9c
claim: C-IQ-011
outcome: BLOCKED_HOST — Fall C
```

## Verdict (one line)

**Kernel + `cdc_acm` bind the Espressif `303a:1001` interface and create sysfs `ttyACM1` (166:1); this LXC guest has no `systemd-udevd` and cannot create `/dev/ttyACM1` (mknod/uevent denied) — so on-chip SPEC cannot be opened from userspace.**

## Phase 1–2 facts

### ACM0 (works) — QinHeng CH343 of .88 COM port

```text
USB 2-3.2  1a86:55d3
  If0 Class=Communications → driver cdc_acm → /sys/.../tty/ttyACM0
  If1 Class=CDC Data       → driver cdc_acm
  /dev/ttyACM0  c 166:0  present
```

### ACM1 (missing /dev) — Espressif native USB of same S3

```text
USB 4-1  303a:1001  Espressif USB JTAG/serial debug unit  serial=68:B6:B3:29:33:9C
  DeviceClass ef/02/01 (misc IAD)
  If0 Class=02/02/00  → driver cdc_acm → /sys/.../tty/ttyACM1   ★
  If1 Class=0a/02/00  → driver cdc_acm
  If2 Class=ff/ff/01  → driver [none]  (JTAG vendor — expected)
  udevadm: DEVNAME=/dev/ttyACM1  MAJOR=166 MINOR=1
  /dev/ttyACM1  ★ MISSING
```

`lsusb -t` confirms If0/If1 of Dev 069 have **Driver=cdc_acm**.

### Comparison

| Step | ACM0 (CH343) | ACM1 (Espressif) |
|------|--------------|------------------|
| USB device | yes | yes |
| Interface | yes | yes |
| Driver | `cdc_acm` | `cdc_acm` |
| sysfs tty | `ttyACM0` | `ttyACM1` |
| `/dev` node | **present** | **absent** |

Same pattern for unrelated `ttyACM2` (other CH343): sysfs yes, `/dev` missing.

## Root cause (host / LXC)

| Observation | Status |
|-------------|--------|
| `systemd-detect-virt` → **lxc** | `FACT` |
| `systemd-udevd is not running` | `FACT` (`udevadm settle`) |
| Write to `ttyACM1/uevent` → Permission denied | `FACT` |
| `mknod /dev/ttyACM1 c 166 1` → Permission denied / sudo needs password | `FACT` |
| `/sys/.../cdc_acm/{bind,unbind}` → Read-only filesystem | `FACT` |
| User `CapEff` empty | `FACT` |

**INFERENCE:** LXC guest mounts host USB/sysfs but **does not hot-create character devices** for TTYs that appear after container start (or for devices not pre-provisioned). `ttyACM0` was already present as a working node; `ttyACM1`/`ttyACM2` appeared later in sysfs only.

**REJECTED:** Firmware/SPEC bug as cause of missing ACM1 — USB stack + driver bind succeed; failure is **userspace device node**.

**REJECTED:** “No driver bound” — `cdc_acm` is bound.

## Phase 3 repair attempts (this guest)

| Action | Result |
|--------|--------|
| `udevadm trigger` on ttyACM1 | fail — no udevd / permission |
| `mknod` / `sudo -n mknod` | fail |
| `cdc_acm` unbind/bind | fail — sysfs RO |

No firmware change performed (would not create `/dev` node).

## Impact on SPEC

Firmware `SPECINFO` on UART: `transports:["USB"]` → UART SPEC returns `ERR transport` (prior lab).  
Without `/dev/ttyACM1`, native USB cannot be opened → **SPEC not runnable in this guest**.

## What would unblock (outside this guest / ops)

On **Proxmox/LXC host** (not done here): allow `c 166:*` (or specifically `166:1`) into the CT, ensure hotplug creates `/dev/ttyACM1`, or run SPEC from a host/VM with working udev. Then re-run Phase 4–5 only.

## Resolution (same day)

Fall C unblocked via Proxmox host: CT100 `dev6: path=/dev/ttyACM1` — see [`ACM1-FIX-AND-SPEC.md`](ACM1-FIX-AND-SPEC.md). **C-IQ-011 → FACT.**

## C-IQ-008

Unchanged **FACT** — CAP16 on `/dev/ttyACM0` remains valid.
