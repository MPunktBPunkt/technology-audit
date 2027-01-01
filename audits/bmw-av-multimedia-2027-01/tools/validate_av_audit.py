#!/usr/bin/env python3
"""Validate BMW AV audit JSON artifacts."""
from __future__ import annotations

import json
import sys
from pathlib import Path

AUDIT = Path(__file__).resolve().parents[1]
ALLOWED_WIRE = {"F20-MEASURED", "F20-NOT-CAPTURED"}
EXPECTED_SYMBOLS = {
    "av_create",
    "av_requestConnection",
    "av_connectionGranted",
    "av_connectionDenied",
    "av_connectionDeactivated",
    "av_closeConnection",
    "av_dispose",
    "av_requestPlayerState",
    "av_playerStateChanged",
    "av_multimediaButtonEvent",
}


def main() -> int:
    errors: list[str] = []
    api = json.loads((AUDIT / "av-api-matrix.json").read_text())
    cap = json.loads((AUDIT / "av-capability-matrix.json").read_text())

    symbols = {r["method"] for r in api["rows"]}
    if symbols != EXPECTED_SYMBOLS:
        errors.append(f"av-api symbol set mismatch: extra={symbols - EXPECTED_SYMBOLS} missing={EXPECTED_SYMBOLS - symbols}")

    seen = set()
    for r in api["rows"]:
        key = (r["method"], r["direction"])
        if key in seen:
            errors.append(f"duplicate api row: {key}")
        seen.add(key)
        if r["wireStatus"] not in ALLOWED_WIRE:
            errors.append(f"bad wireStatus {r['method']}: {r['wireStatus']}")
        if r["wireStatus"] == "F20-MEASURED" and not r.get("f20Evidence"):
            errors.append(f"F20-MEASURED without f20Evidence: {r['method']}")

    for r in cap["rows"]:
        if not r.get("status"):
            errors.append(f"missing capability status: {r.get('capabilityId')}")

    if errors:
        print("FAILED", len(errors))
        for e in errors[:40]:
            print(" -", e)
        return 1
    print("OK", f"symbols={api['symbolCount']}", f"capabilities={cap['capabilityCount']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())