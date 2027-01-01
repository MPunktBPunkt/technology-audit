#!/usr/bin/env python3
"""Build av-api-matrix.json and av-capability-matrix.json for BMW AV audit."""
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

HU_TO_APP = {
    "av_connectionGranted",
    "av_connectionDenied",
    "av_connectionDeactivated",
    "av_requestPlayerState",
    "av_multimediaButtonEvent",
}

AAI_USAGE: dict[str, list[str]] = {
    "av_create": ["AVContextHandler.kt:createAvHandle"],
    "av_requestConnection": ["AVContextHandler.kt:av_requestContext"],
    "av_playerStateChanged": ["AVContextHandler.kt:av_playerStateChanged"],
    "av_connectionGranted": ["AVContextHandler.kt:av_connectionGranted", "MusicApp.kt:MusicRemotingClient"],
    "av_connectionDeactivated": ["AVContextHandler.kt:av_connectionDeactivated"],
    "av_requestPlayerState": ["AVContextHandler.kt:av_requestPlayerState"],
    "av_multimediaButtonEvent": ["AVContextHandler.kt:av_multimediaButtonEvent"],
}

# av_requestContext is AAIdrive helper name, not an Etch method
AAI_ALIASES = {"av_requestContext": "maps to av_requestConnection (SOURCE-CODE)"}

ENUMS_AV = ("AVButtonEvent", "AVConnectionType", "AVPlayerState")


def parse_av_methods() -> list[dict]:
    lines = ETCH.read_text().splitlines()
    pending: list[str] = []
    out: list[dict] = []
    sig_re = re.compile(r"^([\w\[\]]+)\s+(\w+)\s*\((.*)\)\s*(throws.*)?;?\s*$")
    for raw in lines:
        line = raw.strip()
        if line.startswith("@"):
            pending.append(line)
            continue
        if not line or line.startswith("//") or line.startswith("enum "):
            pending = []
            continue
        if line.startswith(("struct ", "exception ", "service ", "module ", "}")):
            pending = []
            continue
        m = sig_re.match(line)
        if not m:
            pending = []
            continue
        ret, name, params = m.group(1), m.group(2), m.group(3)
        if not name.startswith("av_"):
            pending = []
            continue
        annot = " ".join(pending)
        pending = []
        hu = name in HU_TO_APP or "@Direction(CLIENT)" in annot
        direction = "HU_TO_APP" if hu else "APP_TO_HU"
        kind = "CALLBACK" if hu else "REQUEST"
        return_blocks = bool(m.group(4))
        out.append(
            {
                "service": "AV",
                "interface": "BMWRemoting",
                "method": name,
                "direction": direction,
                "kind": kind,
                "parameters": params,
                "returnType": ret,
                "signature": f"{ret} {name}({params})",
                "throws": return_blocks,
                "source": "IDriveConnectKit",
                "evidence": ["FACT"],
            }
        )
    return out


def parse_av_enums() -> list[dict]:
    text = ETCH.read_text()
    out = []
    for en in ENUMS_AV:
        m = re.search(rf"enum {en}\s*\((.*?)\);", text, re.DOTALL)
        if m:
            members = [x.strip().rstrip(",") for x in m.group(1).split() if x.strip().rstrip(",")]
            out.append({"enum": en, "members": members, "source": "IDriveConnectKit"})
    return out


def rg_files(pattern: str, root: Path) -> list[str]:
    try:
        proc = subprocess.run(
            ["rg", "-l", pattern, str(root), "-g", "*.kt", "-g", "*.java"],
            capture_output=True,
            text=True,
            timeout=90,
        )
        if proc.returncode not in (0, 1):
            return []
        return [Path(p).name for p in proc.stdout.splitlines() if p.strip()][:8]
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return []


def bca_hits(symbol: str) -> list[str]:
    docs = ["rhmi-audio.md", "protocol-etch.md"]
    hits = []
    for doc in docs:
        path = BCA / doc
        if path.is_file() and symbol in path.read_text(errors="replace"):
            hits.append(f"BMWConnectedAnalysis/docs/{doc}")
    return hits


def harvest_f20(symbols: set[str]) -> dict[str, list[dict]]:
    refs: dict[str, list[dict]] = defaultdict(list)
    pat = re.compile(r'"(?:method|name)"\s*:\s*"([^"]+)"')
    for root in [IDRIVELAB / "docs/examples"]:
        if not root.is_dir():
            continue
        for path in root.rglob("*.jsonl"):
            if "f20-field" not in str(path):
                continue
            cap = path.parent.name
            for i, line in enumerate(path.read_text(errors="replace").splitlines(), 1):
                for mobj in pat.finditer(line):
                    sym = mobj.group(1)
                    if sym.startswith("_result_"):
                        sym = sym[len("_result_") :]
                    if sym in symbols:
                        refs[sym].append(
                            {
                                "captureId": cap,
                                "file": str(path.relative_to(IDRIVELAB)),
                                "line": i,
                                "tier": "F20-MEASURED",
                            }
                        )
    return refs


USER_CAPABILITIES = [
    {
        "id": "connection.entertainment",
        "label": "AV entertainment connection",
        "etchMethods": ["av_requestConnection", "av_connectionGranted"],
    },
    {"id": "playback.play", "label": "Play", "etchMethods": ["av_requestPlayerState", "av_playerStateChanged"]},
    {"id": "playback.pause", "label": "Pause", "etchMethods": ["av_requestPlayerState", "av_playerStateChanged"]},
    {"id": "playback.next", "label": "Next", "etchMethods": ["av_multimediaButtonEvent"]},
    {"id": "playback.previous", "label": "Previous", "etchMethods": ["av_multimediaButtonEvent"]},
    {"id": "playback.seek", "label": "Seek (long skip)", "etchMethods": ["av_multimediaButtonEvent"]},
    {"id": "metadata.track", "label": "Track title", "etchMethods": []},
    {"id": "metadata.artist", "label": "Artist", "etchMethods": []},
    {"id": "metadata.album", "label": "Album", "etchMethods": []},
    {"id": "metadata.cover", "label": "Cover art", "etchMethods": []},
    {"id": "metadata.source", "label": "Media source", "etchMethods": ["av_requestConnection"]},
    {"id": "ui.playlist", "label": "Playlist", "etchMethods": []},
    {"id": "ui.queue", "label": "Queue", "etchMethods": []},
    {"id": "ui.browse", "label": "Browse", "etchMethods": []},
    {"id": "ui.search", "label": "Search", "etchMethods": []},
    {"id": "radio", "label": "Radio", "etchMethods": []},
    {"id": "volume", "label": "Volume", "etchMethods": []},
    {"id": "mute", "label": "Mute", "etchMethods": []},
    {"id": "audio_focus", "label": "Audio focus (Android / BMW intent)", "etchMethods": ["av_create", "av_requestConnection"]},
]


def capability_status(cap: dict, f20_refs: dict[str, list[dict]]) -> tuple[str, list[str]]:
    methods = cap["etchMethods"]
    if not methods:
        return "SOURCE-CODE", ["RHMI and/or Android MediaSession and/or CDS — not AV Etch RPC"]
    measured = [m for m in methods if f20_refs.get(m)]
    if measured:
        return "F20-MEASURED", measured
    return "F20-NOT-CAPTURED", methods


def build() -> tuple[list[dict], list[dict], list[dict]]:
    methods = parse_av_methods()
    enums = parse_av_enums()
    symbols = {m["method"] for m in methods}
    f20_refs = harvest_f20(symbols)

    api_rows: list[dict] = []
    for m in methods:
        sym = m["method"]
        caps = f20_refs.get(sym, [])
        if caps:
            wire = "F20-MEASURED"
        else:
            wire = "F20-NOT-CAPTURED"
        aai = rg_files(rf"\.{re.escape(sym)}\b", AAI)
        if not aai and sym in AAI_USAGE:
            aai = ["SOURCE-CODE"]
        addons = rg_files(rf"\b{re.escape(sym)}\b", ADDONS)
        api_rows.append(
            {
                **m,
                "sourceDocumentation": bca_hits(sym),
                "aaidrive": aai if aai else (AAI_USAGE.get(sym) or []),
                "addons": addons,
                "f20Evidence": caps[:6],
                "wireStatus": wire,
                "evidence": ["FACT", wire],
            }
        )

    cap_rows: list[dict] = []
    for cap in USER_CAPABILITIES:
        status, detail = capability_status(cap, f20_refs)
        rhmi = []
        cds = []
        android = []
        if cap["id"].startswith("metadata") or cap["id"].startswith("ui"):
            rhmi = ["BCA rhmi-audio.md multimediaInfoEvent / RHMI models (SOURCE-DOCUMENTATION)"]
            android = ["AAIdrive MediaSession → rhmi_setData (SOURCE-CODE)"]
            cds = ["ENTERTAINMENT_MULTIMEDIA via ContentProvider (Addons bimmerscrobbler SOURCE-CODE)"]
        if cap["id"] in ("volume", "mute"):
            android = ["AudioManager STREAM_MUSIC (AAIdrive MusicAppService BtStatus SOURCE-CODE)"]
        if cap["id"] == "radio":
            status = "UNKNOWN"
        if cap["id"] == "metadata.cover":
            rhmi = ["model 456 / IMAGEDATA F20-MEASURED in music shell — not Etch AV field"]
        cap_rows.append(
            {
                "domain": "AV",
                "capabilityId": cap["id"],
                "label": cap["label"],
                "service": "AV" if cap["etchMethods"] else "mixed",
                "interface": "BMWRemoting" if cap["etchMethods"] else None,
                "method": cap["etchMethods"],
                "direction": None,
                "sourceDocumentation": ["BMWConnectedAnalysis/docs/rhmi-audio.md"] if cap["etchMethods"] else [],
                "bca": bca_hits(cap["etchMethods"][0]) if cap["etchMethods"] else [],
                "aaidrive": AAI_USAGE.get(cap["etchMethods"][0], []) if len(cap["etchMethods"]) == 1 else [],
                "addons": ["bimmerscrobbler: CDS ENTERTAINMENT_MULTIMEDIA only"] if cap["id"].startswith("metadata") else [],
                "f20Evidence": [r for m in cap["etchMethods"] for r in f20_refs.get(m, [])][:4],
                "rhmiRelation": rhmi,
                "cdsRelation": cds,
                "androidRelation": android,
                "status": status,
                "evidence": [status],
                "detail": detail,
            }
        )

    return api_rows, cap_rows, enums


def main() -> None:
    api_rows, cap_rows, enums = build()
    (AUDIT / "av-api-matrix.json").write_text(
        json.dumps(
            {
                "schema": "technology-audit.av-api-matrix.v1",
                "audit": "bmw-av-multimedia-2027-01",
                "symbolCount": len(api_rows),
                "enums": enums,
                "rows": api_rows,
            },
            indent=2,
        )
        + "\n"
    )
    (AUDIT / "av-capability-matrix.json").write_text(
        json.dumps(
            {
                "schema": "technology-audit.av-capability-matrix.v1",
                "audit": "bmw-av-multimedia-2027-01",
                "capabilityCount": len(cap_rows),
                "rows": cap_rows,
            },
            indent=2,
        )
        + "\n"
    )
    f20_n = sum(1 for r in api_rows if r["wireStatus"] == "F20-MEASURED")
    print(f"av_symbols={len(api_rows)} f20_measured={f20_n} capabilities={len(cap_rows)}")


if __name__ == "__main__":
    main()