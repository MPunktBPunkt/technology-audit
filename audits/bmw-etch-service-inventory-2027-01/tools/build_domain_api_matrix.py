#!/usr/bin/env python3
"""Emit info/map/ver api-matrix.json from Kit Etch + inventory symbol lists."""
from __future__ import annotations

import json
import re
from pathlib import Path

ETCH = Path("/home/martin/projects/IDriveConnectKit/idriveconnectkit-etch/BMWRemoting.etch")
INVENTORY = Path(__file__).resolve().parents[1] / "etch-service-inventory.json"
AUDITS = Path(__file__).resolve().parents[2]

HU_EVENTS = {"map_onEvent"}

META = {
    "INFO": {
        "dir": "bmw-info-complete-2027-01",
        "file": "info-api-matrix.json",
        "schema": "technology-audit.info-api-matrix.v1",
        "source_doc": "NOT_FOUND (BCA carapi.md is Intent CarAPI, not info_getSystemInfo)",
        "source_code": "Kit Etch; iDriveLab Etch.kt decode list only",
        "f20_default": "F20-NOT-CAPTURED",
    },
    "MAP": {
        "dir": "bmw-map-complete-2027-01",
        "file": "map-api-matrix.json",
        "schema": "technology-audit.map-api-matrix.v1",
        "source_doc": "BMWConnectedAnalysis/docs/rhmi-map.md",
        "source_code": "Kit Etch only (no AAIdrive/iDriveLab callers)",
        "f20_default": "F20-NOT-CAPTURED",
    },
    "VER": {
        "dir": "bmw-ver-complete-2027-01",
        "file": "ver-api-matrix.json",
        "schema": "technology-audit.ver-api-matrix.v1",
        "source_doc": "NOT_FOUND",
        "source_code": "Kit Etch; AAIdrive CarProber.kt; iDriveLab decoder",
        "f20_default": "F20-NOT-CAPTURED",
    },
}

VER_F20 = {
    "ver_getVersion": {
        "f20": "F20-MEASURED",
        "notes": "F20 field: VersionInfo major=5 minor=3 revision=0 (005, 143542, 143741, 161427, 161554). Desk/sim 7T captures major=4 — separate profile.",
    }
}


def parse_etch_signatures() -> dict[str, str]:
    sig_re = re.compile(r"^([\w\[\]]+)\s+(\w+)\s*\((.*)\)\s*(throws.*)?;?\s*$")
    out: dict[str, str] = {}
    for line in ETCH.read_text().splitlines():
        line = line.strip()
        m = sig_re.match(line)
        if m:
            out[m.group(2)] = f"{m.group(1)} {m.group(2)}({m.group(3)})"
    return out


def service_symbols(service: str) -> list[str]:
    inv = json.loads(INVENTORY.read_text())
    for s in inv["services"]:
        if s["service"] == service:
            return s["methods"] + s["events"]
    raise KeyError(service)


def row_for(sym: str, sigs: dict[str, str], meta: dict) -> dict:
    direction = "HU→App" if sym in HU_EVENTS else "App→HU"
    ret_match = re.match(r"^(\S+)", sigs.get(sym, ""))
    ret = ret_match.group(1) if ret_match else "?"
    params = sigs.get(sym, "").split("(", 1)[-1].rstrip(")") if sym in sigs else ""
    event = "—"
    if sym == "map_onEvent":
        event = "MapEvent"
    f20 = VER_F20.get(sym, {}).get("f20", meta["f20_default"])
    notes = VER_F20.get(sym, {}).get("notes", "")
    return {
        "method": sym,
        "direction": direction,
        "parameters": params,
        "return_": ret if sym not in HU_EVENTS else "callback",
        "event": event,
        "source_doc": meta["source_doc"],
        "source_code": meta["source_code"],
        "f20": f20,
        "notes": notes,
    }


def build_service(service: str) -> None:
    meta = META[service]
    sigs = parse_etch_signatures()
    symbols = service_symbols(service)
    rows = [row_for(s, sigs, meta) for s in symbols]
    payload = {
        "schema": meta["schema"],
        "service": service,
        "method_count": len(rows),
        "rows": rows,
    }
    out = AUDITS / meta["dir"] / meta["file"]
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, indent=2) + "\n")
    print(service, len(rows), "->", out.relative_to(AUDITS))


def main() -> None:
    for svc in ("INFO", "MAP", "VER"):
        build_service(svc)


if __name__ == "__main__":
    main()