#!/usr/bin/env python3
"""Build etch-service-inventory.json and etch-api-matrix.json from Kit + corpus."""
from __future__ import annotations

import json
import re
import subprocess
from collections import defaultdict
from pathlib import Path

AUDIT = Path(__file__).resolve().parents[1]
ETCH = Path("/home/martin/projects/IDriveConnectKit/idriveconnectkit-etch/BMWRemoting.etch")
BCA = Path("/home/martin/projects/BMWConnectedAnalysis/docs")
AAI = Path("/home/martin/projects/AAIdrive")
ADDONS = Path("/home/martin/projects/IDriveConnectAddons")
IDRIVELAB = Path("/home/martin/projects/idrivelab")

PREFIX_TO_SERVICE = {
    "sas": "SAS",
    "info": "INFO",
    "ver": "VER",
    "cds": "CDS",
    "am": "AM",
    "rhmi": "RHMI",
    "av": "AV",
    "map": "MAP",
}

HU_TO_APP = {
    "cds_onPropertyChangedEvent",
    "am_onAppEvent",
    "rhmi_onActionEvent",
    "rhmi_onHmiEvent",
    "av_connectionGranted",
    "av_connectionDenied",
    "av_connectionDeactivated",
    "av_requestPlayerState",
    "av_multimediaButtonEvent",
    "map_onEvent",
}

BCA_BY_SERVICE = {
    "SAS": ["authentication.md"],
    "CDS": ["cds.md"],
    "AM": ["application-manager.md"],
    "RHMI": ["rhmi-events.md", "rhmi-resources.md", "app-behavior.md"],
    "AV": ["rhmi-audio.md"],
    "MAP": ["rhmi-map.md"],
    "INFO": ["carapi.md"],
    "VER": ["protocol-etch.md"],
}

CATEGORIES = {
    "SAS": "SECURITY",
    "VER": "SYSTEM",
    "INFO": "SYSTEM",
    "CDS": "VEHICLE_DATA",
    "AM": "APPLICATION_MANAGEMENT",
    "RHMI": "HMI",
    "AV": "MEDIA_AUDIO",
    "MAP": "NAVIGATION",
}

RELATED_AUDIT = {
    "SAS": "A-2026-186",
    "AM": "A-2026-201",
    "CDS": "A-2026-200",
    "RHMI": "A-2026-198",
}


def parse_etch() -> list[dict]:
    lines = ETCH.read_text().splitlines()
    pending_annot: list[str] = []
    out: list[dict] = []
    sig_re = re.compile(r"^([\w\[\]]+)\s+(\w+)\s*\((.*)\)\s*(throws.*)?;?\s*$")
    for raw in lines:
        line = raw.strip()
        if line.startswith("@"):
            pending_annot.append(line)
            continue
        if not line or line.startswith("//") or line.startswith("enum "):
            pending_annot = []
            continue
        if line.startswith(("struct ", "exception ", "service ", "module ", "}")):
            pending_annot = []
            continue
        m = sig_re.match(line)
        if not m:
            pending_annot = []
            continue
        ret, name, params = m.group(1), m.group(2), m.group(3)
        annot = " ".join(pending_annot)
        pending_annot = []
        direction = "HU→APP" if name in HU_TO_APP or "@Direction(CLIENT)" in annot else "APP→HU"
        prefix = name.split("_", 1)[0]
        service = PREFIX_TO_SERVICE.get(prefix, prefix.upper())
        sym_type = "event" if direction == "HU→APP" else "method"
        out.append(
            {
                "service": service,
                "interface": "BMWRemoting",
                "symbol": name,
                "direction": direction,
                "returnType": ret,
                "signature": f"{ret} {name}({params})",
                "sym_type": sym_type,
            }
        )
    return out


def rg_count(pattern: str, root: Path) -> int:
    try:
        proc = subprocess.run(
            ["rg", "-l", pattern, str(root), "-g", "*.kt", "-g", "*.java"],
            capture_output=True,
            text=True,
            timeout=90,
        )
        if proc.returncode not in (0, 1):
            return 0
        return len([x for x in proc.stdout.splitlines() if x.strip()])
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return 0


def bca_documents_symbol(service: str, symbol: str) -> bool:
    docs = BCA_BY_SERVICE.get(service, []) + ["protocol-etch.md"]
    for doc in docs:
        path = BCA / doc
        if path.is_file() and symbol in path.read_text(errors="replace"):
            return True
    return False


def harvest_captures(methods: list[dict]) -> dict[str, set[str]]:
    known = {m["symbol"] for m in methods}
    refs: dict[str, set[str]] = defaultdict(set)
    pat = re.compile(r'"(?:method|name)"\s*:\s*"([^"]+)"')
    for root in [IDRIVELAB / "docs/examples"]:
        if not root.is_dir():
            continue
        for path in root.rglob("*.jsonl"):
            tier = "F20-MEASURED" if "f20-field" in str(path) else "LAB-MEASURED"
            cap_id = path.parent.name
            for line in path.read_text(errors="replace").splitlines():
                for mobj in pat.finditer(line):
                    sym = mobj.group(1)
                    if sym.startswith("_result_"):
                        sym = sym[len("_result_") :]
                    if sym in known:
                        refs[sym].add(f"{cap_id}|{path.name}|{tier}")
    return refs


def build() -> tuple[list[dict], list[dict]]:
    methods = parse_etch()
    capture_refs = harvest_captures(methods)
    api_rows: list[dict] = []
    for m in methods:
        sym = m["symbol"]
        caps = sorted(capture_refs.get(sym, []))
        f20 = any("|F20-MEASURED" in c for c in caps)
        lab = any("|LAB-MEASURED" in c for c in caps)
        if f20:
            classification = "F20-MEASURED"
            f20_flag = "yes"
        elif lab:
            classification = "LAB-MEASURED"
            f20_flag = "lab-only"
        else:
            classification = "F20-NOT-CAPTURED"
            f20_flag = "no"
        api_rows.append(
            {
                **m,
                "idriveConnectKit": True,
                "bmwConnectedAnalysis": bca_documents_symbol(m["service"], sym),
                "aaidrive": rg_count(rf"\.{re.escape(sym)}\b", AAI) > 0,
                "addons": rg_count(rf"\.{re.escape(sym)}\b", ADDONS) > 0,
                "idrivelab": rg_count(rf"\b{re.escape(sym)}\b", IDRIVELAB) > 0,
                "f20Measured": f20_flag,
                "f20Captures": sorted({c.split("|")[0] for c in caps})[:12],
                "captureRefs": caps[:4],
                "semanticStatus": "proven" if m["service"] in ("SAS", "AM", "RHMI", "CDS") and f20 else "unknown",
                "evidence": classification,
                "notes": "",
            }
        )

    by_service: dict[str, list[dict]] = defaultdict(list)
    for row in api_rows:
        by_service[row["service"]].append(row)

    inventory: list[dict] = []
    for svc in sorted(by_service):
        rows = by_service[svc]
        caps: set[str] = set()
        for r in rows:
            caps.update(r["f20Captures"])
        f20_any = any(r["f20Measured"] == "yes" for r in rows)
        inventory.append(
            {
                "service": svc,
                "interface": "BMWRemoting",
                "category": CATEGORIES.get(svc, "UNKNOWN"),
                "source": {
                    "idriveConnectKit": True,
                    "bmwConnectedAnalysis": any(r["bmwConnectedAnalysis"] for r in rows),
                    "aaidrive": any(r["aaidrive"] for r in rows),
                    "idriveConnectAddons": any(r["addons"] for r in rows),
                    "idrivelab": any(r["idrivelab"] for r in rows),
                },
                "methods": [r["symbol"] for r in rows if r["sym_type"] == "method"],
                "events": [r["symbol"] for r in rows if r["sym_type"] == "event"],
                "f20Evidence": {
                    "observed": f20_any,
                    "captureIds": sorted(caps)[:24],
                    "methodEvidence": [r["symbol"] for r in rows if r["f20Measured"] == "yes"],
                },
                "classification": "F20-MEASURED" if f20_any else "F20-NOT-CAPTURED",
                "notes": "",
                "relatedAudit": RELATED_AUDIT.get(svc),
            }
        )
    return inventory, api_rows


def main() -> None:
    inventory, api_rows = build()
    (AUDIT / "etch-service-inventory.json").write_text(
        json.dumps(
            {"schema": "technology-audit.etch-service-inventory.v1", "serviceCount": len(inventory), "services": inventory},
            indent=2,
        )
    )
    (AUDIT / "etch-api-matrix.json").write_text(
        json.dumps(
            {"schema": "technology-audit.etch-api-matrix.v1", "symbolCount": len(api_rows), "rows": api_rows},
            indent=2,
        )
    )
    f20_n = sum(1 for r in api_rows if r["f20Measured"] == "yes")
    print(f"services={len(inventory)} symbols={len(api_rows)} f20_measured_symbols={f20_n}")


if __name__ == "__main__":
    main()