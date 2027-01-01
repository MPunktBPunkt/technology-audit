#!/usr/bin/env python3
"""Invariants for cds-capability-matrix.json (post measuredClass grading)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

AUDIT = Path(__file__).resolve().parents[1]
MEASURED_CLASS_FOR_F20 = {"VALUE"}


def main() -> int:
    path = AUDIT / "cds-capability-matrix.json"
    data = json.loads(path.read_text())
    errors: list[str] = []
    summary = data.get("summary") or {}

    for row in data["rows"]:
        mc = row.get("measured_class")
        f20 = row.get("f20")
        if f20 == "F20-MEASURED" and mc not in MEASURED_CLASS_FOR_F20:
            errors.append(f"F20-MEASURED requires VALUE: {row.get('property')} class={mc}")
        if mc in ("ERROR", "SENTINEL", "EMPTY") and f20 == "F20-MEASURED":
            errors.append(f"{mc} must not be F20-MEASURED: {row.get('property')}")

    value_n = sum(1 for r in data["rows"] if r.get("f20") == "F20-MEASURED")
    if summary.get("f20_value_measured") != value_n:
        errors.append(
            f"summary.f20_value_measured {summary.get('f20_value_measured')} != counted {value_n}"
        )

    if errors:
        print("FAILED", len(errors))
        for e in errors[:30]:
            print(" -", e)
        return 1
    print("OK", f"rows={data['row_count']}", f"value_measured={value_n}")
    return 0


if __name__ == "__main__":
    sys.exit(main())