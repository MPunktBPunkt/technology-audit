#!/usr/bin/env python3
"""Build sas-api-matrix.json from pinned Etch + A-2026-202 inventory F20 flags."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from _sas_etch_paths import AUDIT, INV, etch_source_for_build

ETCH = etch_source_for_build()
API_INV = Path(__file__).resolve().parents[2] / "bmw-etch-service-inventory-2027-01/etch-api-matrix.json"

ALT_AUDITS: dict[str, list[str]] = {
    "sas_certificate": ["connected-sas-auth-2026-11-06", "sas-auth-field-crypto-2026-11-21", "f20-sas-wire-186"],
    "sas_login": ["connected-sas-auth-2026-11-06", "sas-auth-field-crypto-2026-11-21", "f20-sas-wire-186"],
    "sas_crl": ["connected-sas-auth-2026-11-06"],
    "sas_permission": ["connected-sas-auth-2026-11-06"],
    "sas_logout": ["connected-sas-auth-2026-11-06"],
}

OSS: dict[str, str] = {
    "sas_crl": "Kit Etch only — no AAIdrive/iDriveLab caller; not in either partial SAS audit wire narrative",
    "sas_permission": "Kit Etch only — iDriveLab Etch.kt decode symbols; no runtime caller",
    "sas_logout": "Kit + iDriveLab docs (optional on disconnect) — Etch.kt decode only; no .kt caller in idrivelab/AAIdrive",
}


def parse_sigs() -> dict[str, str]:
    sig_re = re.compile(r"^([\w\[\]]+)\s+(\w+)\s*\((.*)\)\s*(throws.*)?;?\s*$")
    out: dict[str, str] = {}
    for line in ETCH.read_text().splitlines():
        line = line.strip()
        if line.startswith("//"):
            continue
        m = sig_re.match(line)
        if m and m.group(2).startswith("sas_"):
            out[m.group(2)] = f"{m.group(1)} {m.group(2)}({m.group(3)})"
    return out


def inv_methods() -> list[str]:
    inv = json.loads(INV.read_text())
    sas = next(s for s in inv["services"] if s["service"] == "SAS")
    return sas["methods"]


def f20_map() -> dict[str, dict]:
    rows = json.loads(API_INV.read_text())["rows"]
    return {r["symbol"]: r for r in rows if r["service"] == "SAS"}


def main() -> None:
    if not ETCH.is_file():
        print(f"Etch source not found: {ETCH}", file=sys.stderr)
        raise SystemExit(1)
    sigs = parse_sigs()
    symbols = inv_methods()
    f20_rows = f20_map()
    out_rows = []
    for sym in symbols:
        inv = f20_rows[sym]
        measured = inv["f20Measured"] == "yes"
        params = sigs.get(sym, "").split("(", 1)[-1].rstrip(")") if sym in sigs else ""
        ret = inv["returnType"]
        notes = OSS.get(sym, "")
        caps = inv.get("f20Captures") or []
        if measured and caps:
            notes = (notes + "; " if notes else "") + f"captures: {', '.join(caps[:6])}"
        if sym == "sas_certificate":
            notes = (notes + "; " if notes else "") + "F20: PKCS#7 wire → 16-byte challenge (measured sizes in A-2026-186)"
        if sym == "sas_login":
            notes = (notes + "; " if notes else "") + "F20: 512-byte signature payload typical (RSA-4096)"
        out_rows.append(
            {
                "method": sym,
                "direction": "App→HU",
                "parameters": params,
                "return_": ret,
                "event": "—",
                "source_doc": "BMWConnectedAnalysis authentication.md (partial)" if sym in ("sas_certificate", "sas_login") else "BCA silent",
                "source_code": "Kit Etch; AAIdrive/iDriveLab use certificate+login on happy path",
                "f20": "F20-MEASURED" if measured else "F20-NOT-CAPTURED",
                "alt_audits": ALT_AUDITS.get(sym, []),
                "notes": notes.strip("; "),
            }
        )
    measured_n = sum(1 for r in out_rows if r["f20"] == "F20-MEASURED")
    payload = {
        "schema": "technology-audit.sas-api-matrix.v1",
        "service": "SAS",
        "method_count": len(out_rows),
        "event_count": 0,
        "f20_measured_count": measured_n,
        "f20_not_captured_count": len(out_rows) - measured_n,
        "rows": out_rows,
    }
    (AUDIT / "sas-api-matrix.json").write_text(json.dumps(payload, indent=2) + "\n")
    print(f"rows={len(out_rows)} f20_measured={measured_n}")


if __name__ == "__main__":
    main()