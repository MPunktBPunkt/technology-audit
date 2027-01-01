#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from _rhmi_etch_paths import (
    EXPECTED_SYMBOL_COUNT,
    INV,
    PINNED_ETCH,
    SERVICE,
    optional_live_kit_etch,
)

AUDIT = Path(__file__).resolve().parents[1]

SIG_RE = re.compile(r"^([\w\[\]]+)\s+(\w+)\s*\((.*)\)\s*(throws.*)?;?\s*$")


def rhmi_symbol_count(etch_path: Path) -> int:
    n = 0
    for line in etch_path.read_text().splitlines():
        s = line.strip()
        if s.startswith("//"):
            continue
        m = SIG_RE.match(s)
        if m and m.group(2).startswith("rhmi_"):
            n += 1
    return n


def symbols_from_inventory() -> list[str]:
    inv = json.loads(INV.read_text())
    for s in inv["services"]:
        if s["service"] == SERVICE:
            return s["methods"] + s["events"]
    raise KeyError(SERVICE)


def main() -> int:
    data = json.loads((AUDIT / "rhmi-api-matrix.json").read_text())
    errors: list[str] = []
    warnings: list[str] = []

    inv_syms = symbols_from_inventory()
    rows = data["rows"]

    if data.get("method_count") != len(rows):
        errors.append(f"method_count {data.get('method_count')} != len(rows) {len(rows)}")
    if len(rows) != EXPECTED_SYMBOL_COUNT:
        errors.append(f"expected {EXPECTED_SYMBOL_COUNT} RHMI symbols, got {len(rows)}")
    if len(inv_syms) != EXPECTED_SYMBOL_COUNT:
        errors.append(f"inventory RHMI count {len(inv_syms)} != {EXPECTED_SYMBOL_COUNT}")
    if sorted(inv_syms) != sorted(r["method"] for r in rows):
        errors.append("symbol set mismatch vs inventory")
    if data.get("f20_measured_count", 0) + data.get("f20_not_captured_count", 0) != len(rows):
        errors.append("f20_measured_count + f20_not_captured_count != len(rows)")

    if not PINNED_ETCH.is_file():
        errors.append(f"missing pinned Etch excerpt: {PINNED_ETCH}")
    else:
        pinned_n = rhmi_symbol_count(PINNED_ETCH)
        if pinned_n != EXPECTED_SYMBOL_COUNT:
            errors.append(f"pinned Etch rhmi_* count expected {EXPECTED_SYMBOL_COUNT}, got {pinned_n}")
        if pinned_n != len(inv_syms):
            errors.append(f"pinned Etch count {pinned_n} != inventory {len(inv_syms)}")

    live = optional_live_kit_etch()
    if live is not None:
        live_n = rhmi_symbol_count(live)
        if live_n != EXPECTED_SYMBOL_COUNT:
            warnings.append(f"local Kit {live} rhmi_* count {live_n} != {EXPECTED_SYMBOL_COUNT}")
        elif live_n != rhmi_symbol_count(PINNED_ETCH):
            warnings.append("local Kit rhmi_* count differs from pinned excerpt — refresh pinned file")

    if errors:
        for e in errors:
            print(" -", e)
        return 1
    for w in warnings:
        print("WARN", w)
    print(
        "OK",
        f"symbols={len(rows)}",
        f"f20_measured={data['f20_measured_count']}",
        f"etch_pin={PINNED_ETCH.name}",
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())