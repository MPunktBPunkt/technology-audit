#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

AUDIT = Path(__file__).resolve().parents[1]
INV = Path(__file__).resolve().parents[2] / "bmw-etch-service-inventory-2027-01/etch-service-inventory.json"
ETCH_KIT = Path("/home/martin/projects/IDriveConnectKit/idriveconnectkit-etch/BMWRemoting.etch")

SIG_RE = re.compile(r"^([\w\[\]]+)\s+(\w+)\s*\((.*)\)\s*(throws.*)?;?\s*$")


def kit_rhmi_count() -> int:
    n = 0
    for line in ETCH_KIT.read_text().splitlines():
        s = line.strip()
        if s.startswith("//"):
            continue
        m = SIG_RE.match(s)
        if m and m.group(2).startswith("rhmi_"):
            n += 1
    return n


def inv_symbols() -> list[str]:
    inv = json.loads(INV.read_text())
    rhmi = next(s for s in inv["services"] if s["service"] == "RHMI")
    return rhmi["methods"] + rhmi["events"]


def main() -> int:
    data = json.loads((AUDIT / "rhmi-api-matrix.json").read_text())
    errors = []
    syms = inv_symbols()
    if kit_rhmi_count() != 19:
        errors.append(f"Kit rhmi_* count expected 19, got {kit_rhmi_count()}")
    if len(syms) != 19:
        errors.append(f"inventory RHMI count {len(syms)} != 19")
    if data["method_count"] != len(data["rows"]):
        errors.append("method_count != len(rows)")
    if sorted(syms) != sorted(r["method"] for r in data["rows"]):
        errors.append("symbol set != inventory")
    if data.get("f20_measured_count", 0) + data.get("f20_not_captured_count", 0) != len(data["rows"]):
        errors.append("f20 counts do not sum to rows")
    if errors:
        for e in errors:
            print(" -", e)
        return 1
    print("OK", f"symbols={len(data['rows'])}", f"f20_measured={data['f20_measured_count']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())