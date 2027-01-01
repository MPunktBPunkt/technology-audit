#!/usr/bin/env python3
from __future__ import annotations

import json
import sys
from pathlib import Path

AUDIT = Path(__file__).resolve().parents[1]
INV = Path(__file__).resolve().parents[2] / "bmw-etch-service-inventory-2027-01/etch-service-inventory.json"
SERVICE = "MAP"


def symbols_from_inventory() -> list[str]:
    inv = json.loads(INV.read_text())
    for s in inv["services"]:
        if s["service"] == SERVICE:
            return s["methods"] + s["events"]
    raise KeyError(SERVICE)


def main() -> int:
    data = json.loads((AUDIT / "map-api-matrix.json").read_text())
    inv_syms = symbols_from_inventory()
    rows = data["rows"]
    errors = []
    if data.get("method_count") != len(rows):
        errors.append(f"method_count {data.get('method_count')} != len(rows) {len(rows)}")
    if len(rows) != 12:
        errors.append(f"expected 12 MAP symbols, got {len(rows)}")
    if sorted(inv_syms) != sorted(r["method"] for r in rows):
        errors.append("symbol set mismatch vs inventory")
    if errors:
        for e in errors:
            print(" -", e)
        return 1
    print("OK", f"symbols={len(rows)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())