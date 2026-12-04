#!/usr/bin/env python3
"""Read-only ESP32 / ESP32-S3 system inventory.

This tool never calls esptool write-flash, erase-flash, erase-region,
write-flash-status, write-mem, load-ram, or espefuse. It does not program
eFuses. Serial identification and flash reads reset the chip into the ROM
download mode and, by default, hard-reset it afterwards so the application
can boot again. NVS and NVS-key partitions are not read (they may hold
credentials).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import socket
import struct
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
import zlib
from datetime import datetime, timezone
from pathlib import Path

TOOL_VERSION = "0.1.0"

# Public ESP-IDF esp_partition.h values (Arduino core 3.3.11).
PART_MAGIC = 0x50AA
PART_MAGIC_MD5 = 0xEBEB
PART_TYPE_APP = 0x00
PART_TYPE_DATA = 0x01

APP_SUBTYPE = {
    0x00: "factory",
    0x20: "test",
}
for _i in range(16):
    APP_SUBTYPE[0x10 + _i] = f"ota_{_i}"

DATA_SUBTYPE = {
    0x00: "ota",
    0x01: "phy",
    0x02: "nvs",
    0x03: "coredump",
    0x04: "nvs_keys",
    0x05: "efuse_em",
    0x06: "undefined",
    0x80: "esphttpd",
    0x81: "fat",
    0x82: "spiffs",
    0x83: "littlefs",
    0x90: "tee_ota",
}

# Never read these subtypes. NVS can store Wi-Fi credentials.
SECRET_DATA_SUBTYPES = {0x02, 0x04}

OTA_STATE = {
    0x0: "ESP_OTA_IMG_NEW",
    0x1: "ESP_OTA_IMG_PENDING_VERIFY",
    0x2: "ESP_OTA_IMG_VALID",
    0x3: "ESP_OTA_IMG_INVALID",
    0x4: "ESP_OTA_IMG_ABORTED",
    0xFFFFFFFF: "ESP_OTA_IMG_UNDEFINED",
}

ESPT_ALLOW = {
    "chip-id",
    "flash-id",
    "read-mac",
    "get-security-info",
    "read-flash-status",
    "read-flash",
    "image-info",
    "version",
    "elf2image",
}

HTTP_PATHS = (
    "/api/status",
    "/api/diag/boot",
    "/api/diag/saved",
    "/api/diag/recovery",
    "/api/ui/tabs",
    "/api/iq/status",
    "/api/wifi/extra",
)

SDKCONFIG_KEYS = (
    "CONFIG_IDF_TARGET",
    "CONFIG_ESPTOOLPY_FLASHMODE",
    "CONFIG_ESPTOOLPY_FLASHFREQ",
    "CONFIG_ESPTOOLPY_FLASHSIZE",
    "CONFIG_ESP_DEFAULT_CPU_FREQ_MHZ",
    "CONFIG_XTAL_FREQ",
    "CONFIG_ESP_CONSOLE_UART",
    "CONFIG_ESP_CONSOLE_USB_SERIAL_JTAG",
    "CONFIG_ESP_CONSOLE_USB_CDC",
    "CONFIG_FREERTOS_HZ",
    "CONFIG_FREERTOS_UNICORE",
    "CONFIG_FREERTOS_USE_TICKLESS_IDLE",
    "CONFIG_ESP_TASK_WDT_EN",
    "CONFIG_ESP_TASK_WDT_TIMEOUT_S",
    "CONFIG_ESP_WIFI_ENABLED",
    "CONFIG_BT_ENABLED",
    "CONFIG_BT_NIMBLE_ENABLED",
    "CONFIG_BT_BLUEDROID_ENABLED",
    "CONFIG_TINYUSB_ENABLED",
    "CONFIG_SPIRAM",
    "CONFIG_SPIRAM_MODE_QUAD",
    "CONFIG_SPIRAM_MODE_OCT",
    "CONFIG_SECURE_BOOT",
    "CONFIG_FLASH_ENCRYPTION_ENABLED",
    "CONFIG_ESP_PHY_ENABLE_USB",
    "CONFIG_ARDUINO_IDF_BRANCH",
)

STRING_PATTERNS = (
    re.compile(rb"ESP-IDF v[0-9][0-9A-Za-z.\-]*"),
    re.compile(rb"v5\.[0-9]+\.[0-9]+"),
    re.compile(rb"FreeRTOS Kernel V[0-9][0-9A-Za-z.\- ]{0,40}"),
    re.compile(rb"xtensa-esp[0-9a-z\-]*gcc[^\x00]{0,80}"),
    re.compile(rb"GCC: \(crosstool-NG [^)]+\) [0-9][^\x00]{0,40}"),
    re.compile(rb"crosstool-NG esp-[0-9][^\x00]{0,40}"),
    re.compile(rb"NimBLE[^\x00]{0,40}"),
    re.compile(rb"arduino-lib-builder"),
    re.compile(rb"ee57070"),
)


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def safe_name(text: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "_", text).strip("_") or "item"


def log(verbose: bool, msg: str) -> None:
    if verbose:
        print(msg, file=sys.stderr)


def find_esptool(explicit: str | None) -> str | None:
    if explicit:
        return explicit
    env = os.environ.get("ESPTOOL")
    if env:
        return env
    found = shutil.which("esptool") or shutil.which("esptool.py")
    if found:
        return found
    candidates = [
        Path.home() / ".platformio/penv/bin/esptool",
        Path("/home/martin/projects/esp-iq/.venv-lab/bin/esptool"),
        Path.home() / ".espressif/python_env/idf5.3_py3.13_env/bin/esptool.py",
    ]
    for path in candidates:
        if path.is_file():
            return str(path)
    return None


def run_cmd(cmd: list[str], timeout: int, verbose: bool) -> dict:
    log(verbose, "+ " + " ".join(cmd))
    try:
        proc = subprocess.run(
            cmd,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=timeout,
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        return {
            "cmd": cmd,
            "timeout_s": timeout,
            "returncode": None,
            "stdout": exc.stdout or "",
            "stderr": (exc.stderr or "") + f"\nTIMEOUT after {timeout}s",
            "status": "TIMEOUT",
        }
    except OSError as exc:
        return {
            "cmd": cmd,
            "returncode": None,
            "stdout": "",
            "stderr": str(exc),
            "status": "ERROR",
        }
    status = "OK" if proc.returncode == 0 else "ERROR"
    return {
        "cmd": cmd,
        "returncode": proc.returncode,
        "stdout": proc.stdout,
        "stderr": proc.stderr,
        "status": status,
    }


def esptool_cmd(
    esptool: str,
    port: str | None,
    baud: int,
    after: str,
    args: list[str],
    timeout: int,
    verbose: bool,
) -> dict:
    if not args or args[0] not in ESPT_ALLOW:
        raise SystemExit(f"refusing esptool command {args!r}; not in the read-only allowlist")
    cmd = [esptool, "--connect-attempts", "4"]
    if port:
        cmd.extend(["--port", port, "--baud", str(baud), "--before", "default-reset", "--after", after])
    cmd.extend(args)
    result = run_cmd(cmd, timeout, verbose)
    result["text"] = (result.get("stdout") or "") + (result.get("stderr") or "")
    return result


def redact_json_text(text: str) -> str:
    """Drop credential-shaped JSON string fields before they are stored."""

    def repl(match: re.Match[str]) -> str:
        return f'{match.group(1)}"[REDACTED]"'

    return re.sub(
        r'("(?:password|passwd|psk|secret|token|api_key|wifi_password)"\s*:\s*)"(?:[^"\\]|\\.)*"',
        repl,
        text,
        flags=re.I,
    )


def http_get(ip: str, path: str, timeout: float) -> dict:
    url = f"http://{ip}{path}"
    req = urllib.request.Request(url, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read(200_000)
            body = redact_json_text(raw.decode("utf-8", errors="replace"))
            parsed = None
            try:
                parsed = json.loads(body)
            except json.JSONDecodeError:
                parsed = None
            return {
                "url": url,
                "status": resp.status,
                "content_type": resp.headers.get("Content-Type"),
                "body": body,
                "json": parsed,
                "evidence": "RUNTIME",
            }
    except urllib.error.HTTPError as exc:
        body = redact_json_text(exc.read(20_000).decode("utf-8", errors="replace"))
        return {"url": url, "status": exc.code, "body": body, "json": None, "evidence": "RUNTIME"}
    except (urllib.error.URLError, TimeoutError, socket.timeout, OSError) as exc:
        return {"url": url, "status": None, "error": str(exc), "evidence": "RUNTIME"}


def collect_http(ip: str, timeout: float, verbose: bool) -> dict:
    log(verbose, f"HTTP GET {ip} (before any serial reset)")
    out = {"ip": ip, "paths": {}}
    for path in HTTP_PATHS:
        out["paths"][path] = http_get(ip, path, timeout)
    return out


def read_sysfs_text(path: Path) -> str | None:
    try:
        return path.read_text(errors="replace").strip()
    except OSError:
        return None


def usb_parent(start: Path) -> Path | None:
    cur = start
    for _ in range(10):
        if (cur / "idVendor").is_file():
            return cur
        if cur.parent == cur:
            return None
        cur = cur.parent
    return None


def describe_tty(node: str) -> dict:
    dev = Path(f"/sys/class/tty/{Path(node).name}/device")
    rec: dict = {
        "node": node,
        "node_exists": Path(node).exists(),
        "sysfs_device": None,
        "usb": None,
        "evidence": "RUNTIME",
    }
    if not dev.exists():
        rec["note"] = "device node has no sysfs tty device; not opened"
        return rec
    real = dev.resolve()
    rec["sysfs_device"] = str(real)
    usb = usb_parent(real)
    if usb is None:
        rec["note"] = "no USB parent"
        return rec
    ifaces = []
    for iface in sorted(usb.glob("*:*.*")):
        if not iface.is_dir():
            continue
        driver = iface / "driver"
        ifaces.append(
            {
                "name": iface.name,
                "class": read_sysfs_text(iface / "bInterfaceClass"),
                "subclass": read_sysfs_text(iface / "bInterfaceSubClass"),
                "protocol": read_sysfs_text(iface / "bInterfaceProtocol"),
                "driver": driver.resolve().name if driver.exists() else None,
            }
        )
    rec["usb"] = {
        "sysfs": str(usb),
        "vid": read_sysfs_text(usb / "idVendor"),
        "pid": read_sysfs_text(usb / "idProduct"),
        "manufacturer": read_sysfs_text(usb / "manufacturer"),
        "product": read_sysfs_text(usb / "product"),
        "serial": read_sysfs_text(usb / "serial"),
        "bcd_device": read_sysfs_text(usb / "bcdDevice"),
        "speed": read_sysfs_text(usb / "speed"),
        "version": read_sysfs_text(usb / "version"),
        "interfaces": ifaces,
    }
    return rec


def list_tty_nodes() -> list[str]:
    nodes = []
    for pattern in ("/dev/ttyACM*", "/dev/ttyUSB*"):
        nodes.extend(str(p) for p in sorted(Path("/").glob(pattern[1:])))
    return nodes


def parse_kv_lines(text: str) -> dict[str, str]:
    found = {}
    for line in text.splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        if key and value and key not in found:
            found[key] = value
    return found


def parse_chip_text(text: str) -> dict:
    kv = parse_kv_lines(text)
    chip = None
    m = re.search(r"Chip type:\s+(.+)", text)
    if not m:
        m = re.search(r"Chip is (.+)", text)
    if m:
        chip = m.group(1).strip()
    crystal = None
    m = re.search(r"Crystal frequency:\s+([0-9]+\s*MHz)", text)
    if not m:
        m = re.search(r"Crystal is ([0-9]+ ?MHz)", text)
    if m:
        crystal = m.group(1).replace(" ", "")
    features = None
    m = re.search(r"Features: (.+)", text)
    if m:
        features = m.group(1).strip()
    mac = None
    m = re.search(r"^MAC:\s*([0-9A-Fa-f:]{17})", text, re.M)
    if m:
        mac = m.group(1).lower()
    usb_mode = None
    m = re.search(r"USB mode: (.+)", text)
    if m:
        usb_mode = m.group(1).strip()
    chip_id = kv.get("Chip ID")
    return {
        "chip_line": chip,
        "features": features,
        "crystal": crystal,
        "mac_line": mac,
        "usb_mode": usb_mode,
        "chip_id": chip_id,
        "status": "FACT" if chip or chip_id or mac else "UNKNOWN",
        "evidence": "RUNTIME",
    }


def parse_flash_text(text: str) -> dict:
    manu = re.search(r"Manufacturer:\s*([0-9a-fA-Fx]+)", text)
    device = re.search(r"Device:\s*([0-9a-fA-Fx]+)", text)
    size = re.search(r"Detected flash size:\s*(\S+)", text)
    typ = re.search(r"Flash type set in eFuse:\s*(.+)", text)
    return {
        "manufacturer": manu.group(1) if manu else None,
        "device": device.group(1) if device else None,
        "detected_size": size.group(1) if size else None,
        "efuse_flash_type": typ.group(1).strip() if typ else None,
        "status": "FACT" if manu or size else "UNKNOWN",
        "evidence": "FLASH",
    }


def parse_mac_text(text: str) -> dict:
    macs = {}
    for line in text.splitlines():
        m = re.match(r"^(MAC(?:_EXT)?|BASE MAC)\s*:\s*([0-9A-Fa-f:]{11,})", line.strip())
        if m:
            macs[m.group(1)] = m.group(2).lower()
    return {"fields": macs, "status": "FACT" if macs else "UNKNOWN", "evidence": "EFUSE"}


def parse_security_text(text: str) -> dict:
    def flag(label: str) -> str | None:
        m = re.search(rf"{label}:\s*(.+)", text)
        return m.group(1).strip() if m else None

    parsed = {
        "secure_boot": flag("Secure Boot"),
        "flash_encryption": flag("Flash Encryption"),
        "jtag_permanent": "Permanently Disabled" if "JTAG: Permanently Disabled" in text else None,
        "jtag_soft": "Software Access Disabled" if "JTAG: Software Access Disabled" in text else None,
        "usb_access": flag("USB Access"),
        "flags": flag("Flags"),
        "key_purposes_line": flag("Key Purposes"),
        "status": "FACT" if "Secure Boot:" in text or "Flash Encryption:" in text else "UNKNOWN",
        "evidence": "EFUSE",
        "note": "Key purpose names only. Key bytes are not requested.",
    }
    if parsed["jtag_permanent"] is None and parsed["jtag_soft"] is None and parsed["status"] == "FACT":
        parsed["jtag"] = "not reported as disabled"
    return parsed


def parse_image_info(text: str) -> dict:
    def grab(pattern: str) -> str | None:
        m = re.search(pattern, text, re.M)
        return m.group(1).strip() if m else None

    return {
        "image_size": grab(r"Image size:\s*([0-9]+) bytes"),
        "image_type": grab(r"Detected image type:\s*(\S+)"),
        "flash_size": grab(r"^Flash size:\s*(\S+)"),
        "flash_freq": grab(r"^Flash freq:\s*(\S+)"),
        "flash_mode": grab(r"^Flash mode:\s*(\S+)"),
        "segments": grab(r"^Segments:\s*([0-9]+)"),
        "entry": grab(r"Entry point:\s*(\S+)"),
        "checksum": grab(r"Checksum:\s*(\S+)"),
        "validation_hash": grab(r"Validation hash:\s*([0-9a-fA-F]+)"),
        "project_name": grab(r"Project name:\s*(.+)"),
        "app_version": grab(r"App version:\s*(.+)"),
        "compile_time": grab(r"Compile time:\s*(.+)"),
        "elf_sha256": grab(r"ELF file SHA256:\s*([0-9a-fA-F]+)"),
        "esp_idf": grab(r"ESP-IDF:\s*(\S+)"),
        "secure_version": grab(r"Secure version:\s*(\S+)"),
        "bootloader_version": grab(r"Bootloader version:\s*(.+)"),
        "chip_id": grab(r"^Chip ID:\s*(.+)"),
        "status": "FACT" if "ESP-IDF:" in text or "Detected image type:" in text else "UNKNOWN",
        "evidence": "FIRMWARE",
    }


def subtype_name(part_type: int, subtype: int) -> str:
    if part_type == PART_TYPE_APP:
        return APP_SUBTYPE.get(subtype, f"app_0x{subtype:02x}")
    if part_type == PART_TYPE_DATA:
        return DATA_SUBTYPE.get(subtype, f"data_0x{subtype:02x}")
    return f"type{part_type}_0x{subtype:02x}"


def parse_partition_table(blob: bytes) -> dict:
    """Parse an ESP-IDF partition table. Layout from esp_partition_info_t."""
    entries = []
    md5 = None
    if len(blob) < 32:
        return {"entries": [], "md5": None, "status": "UNKNOWN", "reason": "short read"}
    offset = 0
    while offset + 32 <= len(blob) and offset < 0xC00:
        magic, typ, sub, pos, size, label, flags = struct.unpack_from("<HBBII16sI", blob, offset)
        if magic == PART_MAGIC_MD5:
            md5 = blob[offset + 16 : offset + 32].hex()
            break
        if magic != PART_MAGIC:
            break
        name = label.split(b"\x00", 1)[0].decode("latin-1", errors="replace")
        entries.append(
            {
                "name": name,
                "type": typ,
                "type_name": "app" if typ == PART_TYPE_APP else "data" if typ == PART_TYPE_DATA else f"0x{typ:02x}",
                "subtype": sub,
                "subtype_name": subtype_name(typ, sub),
                "offset": pos,
                "size": size,
                "flags": flags,
                "encrypted_flag": bool(flags & 1),
                "readonly_flag": bool(flags & 2),
            }
        )
        offset += 32
    status = "FACT" if entries else "UNKNOWN"
    return {
        "entries": entries,
        "md5": md5,
        "bytes_parsed": offset,
        "status": status,
        "evidence": "PARTITION",
        "decoder": "esp_partition_info_t magic 0x50AA, Arduino-ESP32 3.3.11 esp_partition.h subtype names",
    }


def parse_otadata(blob: bytes) -> dict:
    """Two esp_ota_select_entry_t records. CRC32 is over ota_seq only."""
    entries = []
    for index in range(2):
        off = index * 32
        if off + 32 > len(blob):
            break
        seq, label, state, crc = struct.unpack_from("<I20sII", blob, off)
        # IDF bootloader_common_ota_select_crc() is esp_rom_crc32_le(UINT32_MAX, &ota_seq, 4).
        # Python zlib.crc32(little-endian seq, 0xFFFFFFFF) reproduced the stored word on the
        # 2026-12-04 boards. zlib.crc32(data) with the default init does not.
        calc = zlib.crc32(struct.pack("<I", seq), 0xFFFFFFFF) & 0xFFFFFFFF
        entries.append(
            {
                "slot": index,
                "ota_seq": seq,
                "seq_label_hex": label.hex(),
                "ota_state": state,
                "ota_state_name": OTA_STATE.get(state, "UNKNOWN"),
                "crc": crc,
                "crc_matches_ota_seq": calc == crc,
            }
        )
    valid = [e for e in entries if e["crc_matches_ota_seq"] and e["ota_seq"] not in (0, 0xFFFFFFFF)]
    selected = None
    if valid:
        selected = max(valid, key=lambda e: e["ota_seq"])["slot"]
    return {
        "entries": entries,
        "selected_slot_by_max_valid_seq": selected,
        "evidence": "PARTITION",
        "decoder": "esp_ota_select_entry_t from Arduino core 3.3.11 esp_flash_partitions.h",
        "status": "FACT" if any(e["crc_matches_ota_seq"] for e in entries) else "UNKNOWN",
    }


def image_len_from_info(info: dict, blob_len: int) -> int | None:
    raw = info.get("image_size")
    if not raw:
        return None
    try:
        size = int(raw)
    except ValueError:
        return None
    if 0 < size <= blob_len:
        return size
    return None


def collect_usb(ports: list[str]) -> list[dict]:
    wanted = set(ports)
    nodes = list_tty_nodes()
    for port in ports:
        if port not in nodes:
            nodes.append(port)
    out = []
    for node in nodes:
        if wanted and node not in wanted and Path(node).name not in {Path(p).name for p in wanted}:
            # Still record every currently enumerated tty so unused ports are visible.
            pass
        out.append(describe_tty(node))
    return out


def default_arduino_sdk() -> Path | None:
    root = Path.home() / ".arduino15/packages/esp32/tools/esp32s3-libs/3.3.11"
    return root if root.is_dir() else None


def collect_sdk(sdk: Path | None) -> dict:
    if sdk is None or not sdk.is_dir():
        return {"path": None, "status": "UNKNOWN", "reason": "arduino esp32s3-libs path not supplied"}
    libs = sorted(p.name for p in (sdk / "lib").glob("*.a")) if (sdk / "lib").is_dir() else []
    variants = []
    for child in sorted(sdk.iterdir()):
        if child.is_dir() and any(child.glob("*.a")):
            variants.append(
                {
                    "name": child.name,
                    "libraries": sorted(p.name for p in child.glob("*.a")),
                }
            )
    includes = []
    inc = sdk / "include"
    if inc.is_dir():
        includes = sorted(p.name for p in inc.iterdir() if p.is_dir())
    freertos = sdk / "include/freertos/FreeRTOS-Kernel/include/freertos/task.h"
    freertos_line = None
    if freertos.is_file():
        for line in freertos.read_text(errors="replace").splitlines():
            if "FreeRTOS Kernel" in line or "tskKERNEL_VERSION_NUMBER" in line:
                freertos_line = line.strip()
                if "tskKERNEL_VERSION_NUMBER" in line and '"' in line:
                    break
        # Prefer the version macro if present.
        text = freertos.read_text(errors="replace")
        m = re.search(r'tskKERNEL_VERSION_NUMBER\s+"([^"]+)"', text)
        if m:
            freertos_line = m.group(1)
    idf_h = sdk / "include/esp_common/include/esp_idf_version.h"
    idf_version = None
    if idf_h.is_file():
        text = idf_h.read_text(errors="replace")
        majors = re.findall(r"ESP_IDF_VERSION_(MAJOR|MINOR|PATCH)\s+([0-9]+)", text)
        if len(majors) >= 3:
            vals = {k: v for k, v in majors}
            idf_version = f"{vals.get('MAJOR','?')}.{vals.get('MINOR','?')}.{vals.get('PATCH','?')}"
    bootloaders = sorted(p.name for p in (sdk / "bin").glob("bootloader_*.elf")) if (sdk / "bin").is_dir() else []
    return {
        "path": str(sdk),
        "idf_version_header": idf_version,
        "freertos_version_header": freertos_line,
        "common_libraries": libs,
        "memory_variants": variants,
        "include_dirs": includes,
        "bootloader_elfs": bootloaders,
        "status": "FACT",
        "evidence": "SOURCE",
        "linked_into_firmware": "UNKNOWN",
        "linked_reason": "no ELF map for the running image was supplied",
    }


def parse_sdkconfig(path: Path) -> dict:
    if not path.is_file():
        return {"path": str(path), "status": "UNKNOWN", "reason": "file missing"}
    text = path.read_text(errors="replace")
    values = {}
    for key in SDKCONFIG_KEYS:
        m = re.search(rf"^#define\s+{key}\s+(?:\"([^\"]*)\"|([0-9]+))", text, re.M)
        if not m:
            m = re.search(rf"^{key}=(.*)$", text, re.M)
            if m:
                values[key] = m.group(1).strip().strip('"')
            continue
        values[key] = m.group(1) if m.group(1) is not None else m.group(2)
    return {
        "path": str(path),
        "selected": values,
        "status": "FACT",
        "evidence": "SOURCE",
        "note": "Values are from this file only. They are not a runtime readout.",
    }


def parse_lock(path: Path) -> dict:
    if not path.is_file():
        return {"path": str(path), "status": "UNKNOWN", "reason": "dependencies.lock missing"}
    text = path.read_text(errors="replace")
    # Do not guess versions from filenames. Record component blocks with an explicit version key.
    components = []
    current = None
    for line in text.splitlines():
        if re.match(r"^\S[^:]*:$", line) and not line.startswith(" ") and line.strip() != "dependencies:":
            name = line.strip()[:-1]
            if name not in {"manifest", "dependencies"}:
                current = {"name": name}
                components.append(current)
                continue
        if current is None:
            continue
        m = re.match(r"^\s+(version|source|git|path|resolved):\s*(.+)$", line)
        if m:
            current[m.group(1)] = m.group(2).strip().strip('"')
    return {
        "path": str(path),
        "components": components,
        "status": "FACT" if components else "UNKNOWN",
        "evidence": "DEPENDENCY_LOCK",
    }


def scan_strings(blob: bytes, limit: int = 80) -> list[str]:
    found: list[str] = []
    seen = set()
    for pattern in STRING_PATTERNS:
        for match in pattern.finditer(blob):
            text = match.group(0).decode("latin-1", errors="replace")
            text = re.sub(r"[\x00-\x1f].*", "", text)[:160]
            if text and text not in seen:
                seen.add(text)
                found.append(text)
            if len(found) >= limit:
                return found
    return found


def analyze_firmware_file(path: Path, esptool: str | None, verbose: bool) -> dict:
    rec: dict = {
        "path": str(path),
        "exists": path.is_file(),
        "size": path.stat().st_size if path.is_file() else None,
        "sha256": sha256_file(path) if path.is_file() else None,
        "evidence": "FIRMWARE",
    }
    if not path.is_file():
        rec["status"] = "UNKNOWN"
        return rec
    data = path.read_bytes()
    rec["strings"] = scan_strings(data)
    if esptool and path.suffix.lower() in {".bin", ".elf"} or (esptool and data[:1] == b"\xe9"):
        info = esptool_cmd(esptool, None, 115200, "no-reset", ["image-info", str(path)], 60, verbose)
        rec["image_info_raw_status"] = info["status"]
        rec["image_info"] = parse_image_info(info["text"])
        rec["image_info_text"] = info["text"]
    else:
        rec["image_info"] = {"status": "UNKNOWN", "reason": "esptool missing or file is not an image"}
    rec["status"] = "FACT"
    return rec


def analyze_bootloader_elf(path: Path, esptool: str | None, verbose: bool) -> dict:
    rec: dict = {"path": str(path), "exists": path.is_file(), "evidence": "SOURCE"}
    if not path.is_file() or not esptool:
        rec["status"] = "UNKNOWN"
        rec["reason"] = "elf or esptool missing"
        return rec
    rec["sha256"] = sha256_file(path)
    text = str(path)
    chip = "esp32s3" if "esp32s3" in text else "esp32" if "esp32-libs" in text else None
    with tempfile.TemporaryDirectory(prefix="esp32-inv-") as tmp:
        out = Path(tmp) / "bootloader.bin"
        cmd = [esptool]
        if chip:
            cmd.extend(["--chip", chip])
        cmd.extend(["elf2image", "-o", str(out), str(path)])
        if cmd[1] not in ESPT_ALLOW and (len(cmd) < 3 or "elf2image" not in cmd):
            raise SystemExit("refusing local esptool command")
        if "elf2image" not in cmd:
            raise SystemExit("refusing local esptool command")
        conv = run_cmd(cmd, 60, verbose)
        conv["text"] = (conv.get("stdout") or "") + (conv.get("stderr") or "")
        rec["elf2image_status"] = conv["status"]
        if conv["status"] != "OK" or not out.is_file():
            rec["status"] = "UNKNOWN"
            rec["stderr"] = (conv.get("text") or "")[-2000:]
            return rec
        blob = out.read_bytes()
        rec["image_sha256"] = sha256_bytes(blob)
        rec["image_size"] = len(blob)
        info = esptool_cmd(esptool, None, 115200, "no-reset", ["image-info", str(out)], 60, verbose)
        rec["image_info"] = parse_image_info(info["text"])
        rec["image_info_text"] = info["text"]
        rec["strings"] = scan_strings(blob)
    readelf = shutil.which("readelf") or shutil.which("xtensa-esp32s3-elf-readelf")
    gcc = Path.home() / ".arduino15/packages/esp32/tools/esp-x32/2601/bin/xtensa-esp32s3-elf-readelf"
    if readelf is None and gcc.is_file():
        readelf = str(gcc)
    if readelf:
        comment = run_cmd([readelf, "-p", ".comment", str(path)], 20, verbose)
        rec["elf_comment"] = (comment.get("stdout") or "")[-2000:]
        rec["elf_comment_status"] = comment["status"]
    rec["status"] = "FACT"
    rec["note"] = "Local conversion of the package ELF. Not a readout of a device."
    return rec


def save_text(directory: Path | None, name: str, text: str) -> None:
    if directory is None:
        return
    directory.mkdir(parents=True, exist_ok=True)
    (directory / name).write_text(text)


def read_flash_region(
    esptool: str,
    port: str,
    baud: int,
    address: int,
    size: int,
    verbose: bool,
    timeout: int,
) -> tuple[dict, bytes | None]:
    with tempfile.TemporaryDirectory(prefix="esp32-inv-flash-") as tmp:
        dest = Path(tmp) / "region.bin"
        result = esptool_cmd(
            esptool,
            port,
            baud,
            "hard-reset",
            ["read-flash", hex(address), hex(size), str(dest)],
            timeout,
            verbose,
        )
        if result["status"] != "OK" or not dest.is_file():
            return result, None
        return result, dest.read_bytes()


def inventory_port(
    port: str,
    esptool: str,
    baud: int,
    read_meta: bool,
    verbose: bool,
    evidence_dir: Path | None,
) -> dict:
    tag = safe_name(port)
    usb = describe_tty(port)
    rec: dict = {
        "port": port,
        "usb": usb,
        "policy": {
            "flash_write": False,
            "efuse_program": False,
            "nvs_bytes_read": False,
            "resets_into_download_mode": True,
        },
    }
    if not usb.get("usb") and not Path(port).exists():
        rec["esptool"] = {"status": "UNKNOWN", "reason": "port missing"}
        return rec
    if Path(port).exists() and not usb.get("sysfs_device"):
        rec["esptool"] = {
            "status": "UNKNOWN",
            "reason": "tty node has no sysfs device; not opened",
        }
        return rec

    probe = esptool_cmd(esptool, port, baud, "hard-reset", ["chip-id"], 35, verbose)
    if probe["status"] != "OK":
        log(verbose, f"{port}: chip-id failed at {baud}, retrying 115200")
        baud = 115200
        probe = esptool_cmd(esptool, port, baud, "hard-reset", ["chip-id"], 35, verbose)
    commands = [
        ("chip-id", probe),
        ("flash-id", None),
        ("read-mac", None),
        ("get-security-info", None),
        ("read-flash-status", None),
    ]
    raw = {"chip-id": {"status": probe["status"], "returncode": probe["returncode"], "text": probe["text"]}}
    save_text(evidence_dir, f"{tag}-chip-id.txt", probe["text"])
    for name, _preset in commands[1:]:
        result = esptool_cmd(esptool, port, baud, "hard-reset", [name], 40, verbose)
        raw[name] = {"status": result["status"], "returncode": result["returncode"], "text": result["text"]}
        save_text(evidence_dir, f"{tag}-{name}.txt", result["text"])
    rec["baud"] = baud
    rec["esptool_raw_status"] = {k: v["status"] for k, v in raw.items()}
    chip_text = raw["chip-id"]["text"] + "\n" + raw["flash-id"]["text"]
    rec["chip"] = parse_chip_text(chip_text)
    rec["flash_id"] = parse_flash_text(raw["flash-id"]["text"])
    rec["mac"] = parse_mac_text(raw["read-mac"]["text"] + "\n" + raw["chip-id"]["text"])
    rec["security"] = parse_security_text(raw["get-security-info"]["text"])
    rec["flash_status_text"] = raw["read-flash-status"]["text"]
    if raw["chip-id"]["status"] != "OK" and raw["flash-id"]["status"] != "OK":
        rec["connect"] = "ERROR"
        rec["connect_excerpt"] = raw["chip-id"]["text"][-1500:]
        return rec
    rec["connect"] = "OK"
    if not read_meta:
        rec["partitions"] = {"status": "UNKNOWN", "reason": "flash meta read not requested"}
        return rec

    boot = read_flash_region(esptool, port, baud, 0x0, 0x8000, verbose, 90)
    part = read_flash_region(esptool, port, baud, 0x8000, 0x1000, verbose, 60)
    rec["bootloader"] = {"status": "UNKNOWN", "evidence": "FLASH"}
    rec["partitions"] = {"status": "UNKNOWN", "evidence": "PARTITION"}
    if boot[1] is None:
        rec["bootloader"]["reason"] = "read-flash 0x0 0x8000 failed"
        rec["bootloader"]["excerpt"] = (boot[0].get("text") or "")[-1500:]
    else:
        info = None
        with tempfile.NamedTemporaryFile(suffix=".bin") as tmp:
            tmp.write(boot[1])
            tmp.flush()
            info_run = esptool_cmd(esptool, None, baud, "no-reset", ["image-info", tmp.name], 30, verbose)
            info = parse_image_info(info_run["text"])
            save_text(evidence_dir, f"{tag}-bootloader-image-info.txt", info_run["text"])
        size = image_len_from_info(info, len(boot[1])) if info else None
        image_bytes = boot[1][:size] if size else boot[1]
        rec["bootloader"] = {
            "status": "FACT",
            "evidence": "FLASH",
            "slot_sha256": sha256_bytes(boot[1]),
            "image_sha256": sha256_bytes(image_bytes),
            "image_info": info,
            "strings": scan_strings(image_bytes),
            "bytes_stored": False,
        }
    if part[1] is None:
        rec["partitions"] = {
            "status": "UNKNOWN",
            "reason": "read-flash 0x8000 0x1000 failed",
            "excerpt": (part[0].get("text") or "")[-1500:],
        }
        return rec
    table = parse_partition_table(part[1])
    table["table_sha256"] = sha256_bytes(part[1])
    rec["partitions"] = table
    save_text(evidence_dir, f"{tag}-partition-table.json", json.dumps(table, indent=2))

    images = []
    for entry in table.get("entries") or []:
        if entry["type"] != PART_TYPE_APP:
            continue
        if entry["size"] <= 0 or entry["size"] > 4_000_000:
            images.append(
                {
                    "name": entry["name"],
                    "status": "UNKNOWN",
                    "reason": f"partition size {entry['size']} outside the 1..4000000 read cap",
                }
            )
            continue
        head = read_flash_region(esptool, port, baud, entry["offset"], 0x40, verbose, 40)
        if head[1] is None:
            images.append({"name": entry["name"], "status": "UNKNOWN", "reason": "header read failed"})
            continue
        if not head[1] or head[1][0] != 0xE9:
            images.append(
                {
                    "name": entry["name"],
                    "offset": entry["offset"],
                    "partition_size": entry["size"],
                    "status": "FACT",
                    "evidence": "FLASH",
                    "image_magic": head[1][0] if head[1] else None,
                    "note": "first byte is not ESP image magic 0xE9; partition body not read",
                }
            )
            continue
        log(verbose, f"read app {entry['name']} @ {entry['offset']:#x} size {entry['size']}")
        got = read_flash_region(
            esptool,
            port,
            baud,
            entry["offset"],
            entry["size"],
            verbose,
            180,
        )
        if got[1] is None:
            images.append(
                {
                    "name": entry["name"],
                    "status": "UNKNOWN",
                    "reason": "read failed",
                    "excerpt": (got[0].get("text") or "")[-800:],
                }
            )
            continue
        with tempfile.NamedTemporaryFile(suffix=".bin") as tmp:
            tmp.write(got[1])
            tmp.flush()
            info_run = esptool_cmd(esptool, None, baud, "no-reset", ["image-info", tmp.name], 40, verbose)
        info = parse_image_info(info_run["text"])
        save_text(evidence_dir, f"{tag}-{safe_name(entry['name'])}-image-info.txt", info_run["text"])
        size = image_len_from_info(info, len(got[1]))
        image_bytes = got[1][:size] if size else got[1]
        images.append(
            {
                "name": entry["name"],
                "offset": entry["offset"],
                "partition_size": entry["size"],
                "status": info.get("status", "UNKNOWN"),
                "evidence": "FLASH",
                "image_sha256": sha256_bytes(image_bytes) if size else None,
                "image_sha256_covers": "esptool image size, which equals the whole read when image-info is given a padded partition",
                "partition_sha256": sha256_bytes(got[1]),
                "image_info": info,
                "strings": scan_strings(image_bytes[:200_000]),
                "bytes_stored": False,
            }
        )
    rec["app_images"] = images

    ota = []
    for entry in table.get("entries") or []:
        if entry["type"] == PART_TYPE_DATA and entry["subtype"] == 0x00 and entry["size"] <= 0x2000:
            got = read_flash_region(esptool, port, baud, entry["offset"], entry["size"], verbose, 40)
            if got[1] is None:
                ota.append({"name": entry["name"], "status": "UNKNOWN", "reason": "read failed"})
            else:
                parsed = parse_otadata(got[1])
                parsed["name"] = entry["name"]
                parsed["sha256"] = sha256_bytes(got[1])
                ota.append(parsed)
        elif entry["type"] == PART_TYPE_DATA and entry["subtype"] in SECRET_DATA_SUBTYPES:
            ota.append(
                {
                    "name": entry["name"],
                    "subtype_name": entry["subtype_name"],
                    "content": "NOT_READ",
                    "reason": "partition may contain credentials",
                    "evidence": "PARTITION",
                }
            )
        elif entry["type"] == PART_TYPE_DATA and entry["subtype"] == 0x01 and entry["size"] <= 0x10000:
            got = read_flash_region(esptool, port, baud, entry["offset"], entry["size"], verbose, 40)
            if got[1] is None:
                ota.append({"name": entry["name"], "status": "UNKNOWN", "reason": "phy read failed"})
            else:
                ota.append(
                    {
                        "name": entry["name"],
                        "subtype_name": "phy",
                        "sha256": sha256_bytes(got[1]),
                        "size": len(got[1]),
                        "bytes_stored": False,
                        "status": "FACT",
                        "evidence": "PARTITION",
                    }
                )
    rec["data_partitions"] = ota
    return rec


def load_yaml_dependencies(path: Path) -> dict:
    """Record version constraints literally. Do not resolve them."""
    if not path.is_file():
        return {"path": str(path), "status": "UNKNOWN", "reason": "file missing"}
    deps = []
    current = None
    for line in path.read_text(errors="replace").splitlines():
        m = re.match(r"^  ([A-Za-z0-9_./+-]+):\s*(.*)$", line)
        if m and not line.startswith("    "):
            current = {"name": m.group(1)}
            if m.group(2).strip():
                current["constraint"] = m.group(2).strip().strip('"')
            deps.append(current)
            continue
        if current is not None:
            vm = re.match(r"^\s+version:\s*(.+)$", line)
            if vm:
                current["version_constraint"] = vm.group(1).strip().strip('"')
    return {
        "path": str(path),
        "dependencies": deps,
        "status": "FACT" if deps else "UNKNOWN",
        "evidence": "SOURCE",
        "note": "Declared constraints from idf_component.yml. Not a lock, not proof of linkage.",
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="esp32-inventory",
        description="Read-only ESP32 system/firmware inventory. Never writes flash or eFuses.",
    )
    parser.add_argument("--device", help="Label stored in the report. Does not select hardware by itself.")
    parser.add_argument("--port", action="append", default=[], help="Serial port. Repeatable. Opens esptool read-only.")
    parser.add_argument("--ip", help="IPv4/IPv6 of a running HTTP status API. Queried before any serial reset.")
    parser.add_argument("--output", required=True, help="JSON output path.")
    parser.add_argument("--json", action="store_true", help="Accepted for CLI compatibility. Output is always JSON.")
    parser.add_argument("--verbose", action="store_true")
    parser.add_argument("--elf", help="Application ELF to hash and string-scan. Not executed.")
    parser.add_argument("--firmware", action="append", default=[], help="Firmware .bin. Repeatable.")
    parser.add_argument("--bootloader", help="Bootloader ELF or BIN.")
    parser.add_argument("--partition-table", help="Partition table CSV or raw bin.")
    parser.add_argument("--sdkconfig", action="append", default=[], help="sdkconfig or sdkconfig.h. Repeatable.")
    parser.add_argument("--dependencies-lock", help="dependencies.lock path.")
    parser.add_argument("--idf-component-yml", help="idf_component.yml path.")
    parser.add_argument("--arduino-sdk", help="esp32s3-libs directory (core prebuilt SDK).")
    parser.add_argument("--esptool", help="esptool binary.")
    parser.add_argument("--baud", type=int, default=460800)
    parser.add_argument("--evidence-dir", help="Directory for small text evidence. No flash binaries.")
    parser.add_argument(
        "--no-flash-read",
        action="store_true",
        help="Identify the chip only. Do not read bootloader, partition table, or app images.",
    )
    parser.add_argument("--http-timeout", type=float, default=4.0)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    esptool = find_esptool(args.esptool)
    evidence = Path(args.evidence_dir) if args.evidence_dir else None
    if evidence:
        evidence.mkdir(parents=True, exist_ok=True)

    report: dict = {
        "tool": "esp32-inventory",
        "tool_version": TOOL_VERSION,
        "generated_at": utc_now(),
        "device_label": args.device,
        "policy": {
            "flash_write": False,
            "erase": False,
            "efuse_program": False,
            "nvs_bytes_read": False,
            "secret_dump": False,
            "serial_read_resets_chip": bool(args.port),
        },
        "esptool": esptool,
        "unknowns": [],
    }
    if esptool:
        ver = esptool_cmd(esptool, None, args.baud, "no-reset", ["version"], 20, args.verbose)
        report["esptool_version_text"] = (ver.get("text") or "").strip()
    else:
        report["unknowns"].append("esptool binary not found; serial and image-info sections are UNKNOWN")

    report["usb_ttys"] = [describe_tty(n) for n in list_tty_nodes()]
    if args.ip:
        report["http"] = collect_http(args.ip, args.http_timeout, args.verbose)
        if evidence:
            for path, body in report["http"]["paths"].items():
                save_text(evidence, safe_name(path) + ".json", json.dumps(body, indent=2))
    else:
        report["http"] = {"status": "UNKNOWN", "reason": "--ip not given"}

    devices = []
    if args.port and not esptool:
        report["unknowns"].append("ports were requested but esptool is missing")
    for port in args.port:
        if not esptool:
            devices.append({"port": port, "status": "UNKNOWN", "reason": "esptool missing"})
            continue
        log(args.verbose, f"inventory {port}")
        devices.append(
            inventory_port(
                port,
                esptool,
                args.baud,
                read_meta=not args.no_flash_read,
                verbose=args.verbose,
                evidence_dir=evidence,
            )
        )
    report["devices"] = devices

    sdk_path = Path(args.arduino_sdk) if args.arduino_sdk else default_arduino_sdk()
    report["arduino_sdk"] = collect_sdk(sdk_path)

    artifacts = []
    for fw in args.firmware:
        if esptool:
            artifacts.append(analyze_firmware_file(Path(fw), esptool, args.verbose))
        else:
            artifacts.append({"path": fw, "status": "UNKNOWN", "reason": "esptool missing"})
    report["firmware_files"] = artifacts

    if args.elf:
        path = Path(args.elf)
        rec = {
            "path": str(path),
            "exists": path.is_file(),
            "sha256": sha256_file(path) if path.is_file() else None,
            "size": path.stat().st_size if path.is_file() else None,
            "evidence": "ELF",
        }
        if path.is_file():
            rec["strings"] = scan_strings(path.read_bytes()[:8_000_000])
            rec["status"] = "FACT"
        else:
            rec["status"] = "UNKNOWN"
        report["elf"] = rec
    else:
        report["elf"] = {"status": "UNKNOWN", "reason": "--elf not given"}

    if args.bootloader:
        path = Path(args.bootloader)
        if path.suffix == ".elf":
            report["bootloader_artifact"] = analyze_bootloader_elf(path, esptool, args.verbose)
        elif path.is_file() and esptool:
            report["bootloader_artifact"] = analyze_firmware_file(path, esptool, args.verbose)
        else:
            report["bootloader_artifact"] = {"path": str(path), "status": "UNKNOWN"}
    else:
        report["bootloader_artifact"] = {"status": "UNKNOWN", "reason": "--bootloader not given"}

    if args.partition_table:
        path = Path(args.partition_table)
        prec: dict = {"path": str(path), "exists": path.is_file()}
        if path.is_file() and path.suffix.lower() in {".bin", ".img"}:
            prec["parsed"] = parse_partition_table(path.read_bytes())
            prec["sha256"] = sha256_file(path)
            prec["status"] = "FACT"
        elif path.is_file():
            prec["text"] = path.read_text(errors="replace")
            prec["sha256"] = sha256_file(path)
            prec["status"] = "FACT"
            prec["evidence"] = "SOURCE"
            prec["note"] = "CSV text stored as written. Not converted into a flashed table."
        else:
            prec["status"] = "UNKNOWN"
        report["partition_table_file"] = prec
    else:
        report["partition_table_file"] = {"status": "UNKNOWN", "reason": "--partition-table not given"}

    report["sdkconfigs"] = [parse_sdkconfig(Path(p)) for p in args.sdkconfig]
    if args.dependencies_lock:
        report["dependencies_lock"] = parse_lock(Path(args.dependencies_lock))
    else:
        report["dependencies_lock"] = {
            "status": "UNKNOWN",
            "reason": "--dependencies-lock not given",
            "evidence": "DEPENDENCY_LOCK",
        }
    if args.idf_component_yml:
        report["idf_component_yml"] = load_yaml_dependencies(Path(args.idf_component_yml))
    else:
        report["idf_component_yml"] = {"status": "UNKNOWN", "reason": "--idf-component-yml not given"}

    # Fields this tool does not measure, so they cannot be silently filled.
    report["not_measured"] = [
        {"field": "task_list", "status": "UNKNOWN", "reason": "no runtime task-dump API was called"},
        {"field": "cpu_frequency_hz_runtime", "status": "UNKNOWN", "reason": "HTTP status has no CPU Hz field"},
        {"field": "temperature", "status": "UNKNOWN", "reason": "no temperature sensor readout"},
        {"field": "supply_voltage", "status": "UNKNOWN", "reason": "no voltage readout"},
        {"field": "freertos_kernel_git_commit", "status": "UNKNOWN", "reason": "header version is not a kernel git commit"},
        {"field": "wifi_firmware_blob_version", "status": "UNKNOWN", "reason": "no public version string extracted"},
        {"field": "phy_binary_version", "status": "UNKNOWN", "reason": "no public PHY version API was called"},
        {"field": "rf_pll_direct_control", "status": "UNKNOWN", "reason": "this tool does not touch RF registers"},
    ]

    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2, sort_keys=False) + "\n")
    print(str(out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
