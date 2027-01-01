#!/usr/bin/env python3
"""Build rhmi-api-matrix.json from Kit + A-2026-202 inventory F20 flags."""
from __future__ import annotations

import json
import re
from pathlib import Path

AUDIT = Path(__file__).resolve().parents[1]
ETCH = Path("/home/martin/projects/IDriveConnectKit/idriveconnectkit-etch/BMWRemoting.etch")
INVENTORY = Path(__file__).resolve().parents[2] / "bmw-etch-service-inventory-2027-01/etch-service-inventory.json"
API_INV = Path(__file__).resolve().parents[2] / "bmw-etch-service-inventory-2027-01/etch-api-matrix.json"

HU = {"rhmi_onActionEvent", "rhmi_onHmiEvent"}

ALT_AUDITS: dict[str, list[str]] = {
    "rhmi_getCapabilities": ["resource-package-differential"],
    "rhmi_create": ["resource-package-differential", "imagedata-wire", "post-ready-f20"],
    "rhmi_initialize": ["resource-package-differential", "post-ready-f20"],
    "rhmi_checkResource": ["resource-package-differential"],
    "rhmi_setResource": ["resource-package-differential"],
    "rhmi_addActionEventHandler": ["resource-package-differential", "post-ready-f20"],
    "rhmi_addHmiEventHandler": ["id5-events-entic", "post-ready-f20"],
    "rhmi_onActionEvent": ["connected-analysis-desk", "post-ready-f20", "music-handle23"],
    "rhmi_onHmiEvent": ["id5-events-entic", "imagedata-wire"],
    "rhmi_ackActionEvent": ["connected-analysis-desk", "post-ready-f20"],
    "rhmi_setData": ["connected-analysis-desk", "imagedata-wire", "id5-events-entic", "post-ready-f20"],
    "rhmi_setProperty": ["connected-analysis-desk", "imagedata-wire"],
    "rhmi_triggerEvent": ["id5-events-entic", "connected-analysis-desk"],
    "rhmi_create_version": [],
    "rhmi_dispose": [],
    "rhmi_getState": [],
    "rhmi_setState": ["connected-analysis-desk", "post-ready-f20"],
    "rhmi_removeActionEventHandler": [],
    "rhmi_removeHmiEventHandler": [],
}

OSS: dict[str, str] = {
    "rhmi_dispose": "AAIdrive MusicApp/NotificationApp/CarInfoApp — SOURCE-CODE-FACT; F20 jsonl not harvested",
    "rhmi_setState": "iDriveLab AmMenuClient/PidriveCapabilityLabExecutor — SOURCE-CODE-FACT; no F20 wire",
    "rhmi_getState": "iDriveLab Etch.kt decode only",
    "rhmi_create_version": "iDriveLab Etch.kt decode only; AAIdrive NOT_FOUND",
    "rhmi_removeActionEventHandler": "Kit only; AAIdrive/iDriveLab NOT_FOUND",
    "rhmi_removeHmiEventHandler": "Kit only; AAIdrive/iDriveLab NOT_FOUND",
}


def parse_sigs() -> dict[str, str]:
    sig_re = re.compile(r"^([\w\[\]]+)\s+(\w+)\s*\((.*)\)\s*(throws.*)?;?\s*$")
    out: dict[str, str] = {}
    for line in ETCH.read_text().splitlines():
        line = line.strip()
        if line.startswith("//"):
            continue
        m = sig_re.match(line)
        if m and m.group(2).startswith("rhmi_"):
            out[m.group(2)] = f"{m.group(1)} {m.group(2)}({m.group(3)})"
    return out


def inv_symbols() -> list[str]:
    inv = json.loads(INVENTORY.read_text())
    rhmi = next(s for s in inv["services"] if s["service"] == "RHMI")
    return rhmi["methods"] + rhmi["events"]


def f20_map() -> dict[str, dict]:
    rows = json.loads(API_INV.read_text())["rows"]
    return {r["symbol"]: r for r in rows if r["service"] == "RHMI"}


def main() -> None:
    sigs = parse_sigs()
    symbols = inv_symbols()
    f20_rows = f20_map()
    out_rows = []
    for sym in symbols:
        inv = f20_rows[sym]
        measured = inv["f20Measured"] == "yes"
        direction = "HU→App" if sym in HU else "App→HU"
        ret = inv["returnType"]
        params = sigs.get(sym, "").split("(", 1)[-1].rstrip(")") if sym in sigs else ""
        event = "Map args" if sym in HU else "—"
        if sym == "rhmi_onActionEvent":
            event = "actionId + Map args"
        if sym == "rhmi_onHmiEvent":
            event = "componentId, eventId, Map args"
        notes = OSS.get(sym, "")
        caps = inv.get("f20Captures") or []
        if measured and caps:
            notes = (notes + "; " if notes else "") + f"captures: {', '.join(caps[:6])}"
        out_rows.append(
            {
                "method": sym,
                "direction": direction,
                "parameters": params,
                "return_": ret if sym not in HU else "callback",
                "event": event,
                "source_doc": "BMWConnectedAnalysis rhmi-*.md (partial)" if sym
                not in (
                    "rhmi_getCapabilities",
                    "rhmi_create_version",
                    "rhmi_dispose",
                    "rhmi_getState",
                    "rhmi_removeActionEventHandler",
                    "rhmi_removeHmiEventHandler",
                )
                else "BCA partial or NOT_FOUND",
                "source_code": "Kit Etch; AAIdrive/Addons/iDriveLab usage varies",
                "f20": "F20-MEASURED" if measured else "F20-NOT-CAPTURED",
                "alt_audits": ALT_AUDITS.get(sym, []),
                "notes": notes.strip("; "),
            }
        )
    measured_n = sum(1 for r in out_rows if r["f20"] == "F20-MEASURED")
    payload = {
        "schema": "technology-audit.rhmi-api-matrix.v1",
        "service": "RHMI",
        "method_count": len(out_rows),
        "f20_measured_count": measured_n,
        "f20_not_captured_count": len(out_rows) - measured_n,
        "rows": out_rows,
    }
    (AUDIT / "rhmi-api-matrix.json").write_text(json.dumps(payload, indent=2) + "\n")
    print(f"rows={len(out_rows)} f20_measured={measured_n}")


if __name__ == "__main__":
    main()