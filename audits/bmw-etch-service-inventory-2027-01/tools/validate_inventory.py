#!/usr/bin/env python3
"""Consistency checks for etch inventory artifacts."""
from __future__ import annotations

import json
import sys
from pathlib import Path

AUDIT = Path(__file__).resolve().parents[1]
ALLOWED_EVIDENCE = {
    "F20-MEASURED",
    "F20-NOT-CAPTURED",
    "LAB-MEASURED",
    "SOURCE-CODE",
    "SOURCE-DOCUMENTATION",
}


def main() -> int:
    inv = json.loads((AUDIT / "etch-service-inventory.json").read_text())
    api = json.loads((AUDIT / "etch-api-matrix.json").read_text())
    errors: list[str] = []

    svc_symbols = set()
    for svc in inv["services"]:
        for sym in svc["methods"] + svc["events"]:
            if sym in svc_symbols:
                errors.append(f"duplicate symbol in inventory: {sym}")
            svc_symbols.add(sym)
        f20_listed = svc["f20Evidence"]["methodEvidence"]
        for sym in f20_listed:
            row = next((r for r in api["rows"] if r["symbol"] == sym), None)
            if not row:
                errors.append(f"f20 evidence symbol missing from api matrix: {sym}")
            elif row["f20Measured"] != "yes":
                errors.append(f"f20 evidence without f20Measured=yes: {sym}")

    api_symbols = {r["symbol"] for r in api["rows"]}
    if svc_symbols != api_symbols:
        extra = api_symbols - svc_symbols
        missing = svc_symbols - api_symbols
        if extra:
            errors.append(f"api matrix symbols not in service inventory: {sorted(extra)[:5]}")
        if missing:
            errors.append(f"service inventory symbols not in api matrix: {sorted(missing)[:5]}")

    for row in api["rows"]:
        if row["evidence"] not in ALLOWED_EVIDENCE:
            errors.append(f"invalid evidence class: {row['symbol']} -> {row['evidence']}")
        if row["f20Measured"] == "yes" and not row.get("captureRefs") and not row.get("f20Captures"):
            errors.append(f"F20-MEASURED without capture ref: {row['symbol']}")

    if errors:
        print("FAILED", len(errors), "issue(s):")
        for e in errors[:30]:
            print(" -", e)
        return 1
    print("OK", f"services={inv['serviceCount']}", f"symbols={api['symbolCount']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())