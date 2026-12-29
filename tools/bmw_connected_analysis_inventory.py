#!/usr/bin/env python3
"""Extract BMWConnectedAnalysis + IDriveConnectKit Etch inventory for coverage audit."""
from __future__ import annotations

import json
import re
import subprocess
from datetime import date
from pathlib import Path

BCA = Path("/home/martin/projects/BMWConnectedAnalysis")
KIT_ETCH = Path("/home/martin/projects/IDriveConnectKit/idriveconnectkit-etch/BMWRemoting.etch")
AUDIT_DIR = Path(__file__).resolve().parents[1] / "audits/bmw-connected-analysis-coverage-2026-12"


def git_meta(repo: Path) -> dict:
    if not (repo / ".git").exists():
        return {"path": str(repo), "present": False}
    return {
        "path": str(repo),
        "url": subprocess.check_output(["git", "-C", str(repo), "remote", "get-url", "origin"], text=True).strip(),
        "commit": subprocess.check_output(["git", "-C", str(repo), "rev-parse", "HEAD"], text=True).strip(),
        "branch": subprocess.check_output(["git", "-C", str(repo), "branch", "--show-current"], text=True).strip(),
        "last_commit_date": subprocess.check_output(
            ["git", "-C", str(repo), "log", "-1", "--format=%cI"], text=True
        ).strip(),
    }


def read_text(p: Path) -> str:
    return p.read_text(encoding="utf-8", errors="replace")


def docs_inventory() -> list[dict]:
    rows = []
    for md in sorted((BCA / "docs").rglob("*.md")):
        rel = md.relative_to(BCA).as_posix()
        title = ""
        permalink = ""
        for line in read_text(md).splitlines()[:12]:
            if line.startswith("title:"):
                title = line.split(":", 1)[1].strip()
            if line.startswith("permalink:"):
                permalink = line.split(":", 1)[1].strip()
        rows.append(
            {
                "file": rel,
                "title": title,
                "permalink": permalink,
                "bytes": md.stat().st_size,
            }
        )
    return rows


def aidl_inventory() -> list[dict]:
    rows = []
    for aidl in sorted((BCA / "aidl").rglob("*.aidl")):
        rel = aidl.relative_to(BCA).as_posix()
        text = read_text(aidl)
        methods = re.findall(r"^\s*(?:long|void|byte\[\]|String)\s+(\w+)\s*\(", text, re.M)
        rows.append({"file": rel, "methods": methods})
    return rows


def parse_etch_methods(etch: Path) -> list[dict]:
    text = read_text(etch)
    methods = []
    for m in re.finditer(
        r"^\t(?:@AsyncReceiver[^\n]*\n\t)?(?:@Direction[^\n]*\n\t)?(?:@Oneway\n\t)?"
        r"(?:(?:byte\[\]|string|void|int|boolean|Map|VersionInfo)\s+)?"
        r"(\w+)\s*\(([^)]*)\)",
        text,
        re.M,
    ):
        name = m.group(1)
        if name.startswith("_"):
            continue
        domain = name.split("_", 1)[0].upper()
        if domain not in {
            "SAS",
            "CDS",
            "AM",
            "RHMI",
            "AV",
            "MAP",
            "INFO",
            "VER",
        }:
            domain = "ETCH"
        direction = "hu_to_phone" if re.search(r"@Direction\(CLIENT\)", text[max(0, m.start() - 120) : m.start()]) else "phone_to_hu"
        if name.startswith(("rhmi_on", "cds_on", "am_on", "av_", "map_on")) and "request" not in name and "player" not in name and "connection" not in name and "multimedia" not in name:
            # callbacks from HU
            if name.startswith(("av_connection", "av_request", "av_multimedia", "map_on")):
                direction = "hu_to_phone"
        if name in {
            "av_connectionGranted",
            "av_connectionDenied",
            "av_connectionDeactivated",
            "av_requestPlayerState",
            "av_multimediaButtonEvent",
            "cds_onPropertyChangedEvent",
            "am_onAppEvent",
            "rhmi_onActionEvent",
            "rhmi_onHmiEvent",
            "map_onEvent",
        }:
            direction = "hu_to_phone"
        params = [p.strip() for p in m.group(2).split(",") if p.strip()]
        methods.append(
            {
                "name": name,
                "domain": domain,
                "type": "callback" if direction == "hu_to_phone" and name.startswith(("rhmi_on", "cds_on", "am_on", "av_", "map_on")) else "method",
                "direction": direction,
                "parameters_raw": params,
                "source": {"documentation": [], "source_code": ["IDriveConnectKit/idriveconnectkit-etch/BMWRemoting.etch"]},
                "f20_status": "UNKNOWN",
                "evidence": "SOURCE-CODE-FACT",
            }
        )
    return methods


def bca_method_mentions() -> dict[str, list[str]]:
    """Map method name -> doc files that mention it."""
    out: dict[str, list[str]] = {}
    for md in (BCA / "docs").rglob("*.md"):
        text = read_text(md)
        rel = md.relative_to(BCA).as_posix()
        for name in set(re.findall(r"\b(?:rhmi|cds|av|sas|am|map)_[a-zA-Z0-9_]+\b", text)):
            out.setdefault(name, []).append(rel)
    return out


def parse_hmi_events_table() -> list[dict]:
    text = read_text(BCA / "docs/rhmi-events.md")
    events = []
    in_table = False
    for line in text.splitlines():
        if line.strip().startswith("| Event Id |"):
            in_table = True
            continue
        if in_table:
            if not line.strip().startswith("|"):
                if events:
                    break
                continue
            parts = [p.strip() for p in line.split("|")[1:-1]]
            if len(parts) >= 2 and parts[0].isdigit():
                events.append(
                    {
                        "event_id": int(parts[0]),
                        "name": parts[1].strip("`"),
                        "example_args": parts[2] if len(parts) > 2 else "",
                        "direction": "hu_to_phone",
                        "source": "docs/rhmi-events.md",
                        "evidence": "SOURCE-DOCUMENTATION-FACT",
                        "f20_status": "UNKNOWN",
                    }
                )
    return events


def parse_event_params_table() -> list[dict]:
    text = read_text(BCA / "docs/rhmi-events.md")
    params = []
    in_table = False
    for line in text.splitlines():
        if line.strip().startswith("| Param Id |"):
            in_table = True
            continue
        if in_table:
            if not line.strip().startswith("|"):
                if params:
                    break
                continue
            parts = [p.strip() for p in line.split("|")[1:-1]]
            if len(parts) >= 2 and (parts[0].lstrip("-").isdigit() or parts[0] == "-1"):
                params.append(
                    {
                        "param_id": int(parts[0]),
                        "name": parts[1].strip("`"),
                        "notes": parts[2] if len(parts) > 2 else "",
                        "evidence": "SOURCE-DOCUMENTATION-FACT",
                    }
                )
    return params


def parse_properties_table() -> list[dict]:
    text = read_text(BCA / "docs/rhmi-resources.md")
    props = []
    in_table = False
    for line in text.splitlines():
        if "| ID | Name |" in line:
            in_table = True
            continue
        if in_table:
            if not line.strip().startswith("|"):
                if props:
                    break
                continue
            parts = [p.strip() for p in line.split("|")[1:-1]]
            if len(parts) >= 2 and parts[0].isdigit():
                props.append(
                    {
                        "property_id": int(parts[0]),
                        "name": parts[1].strip("`"),
                        "example_values": parts[2] if len(parts) > 2 else "",
                        "evidence": "SOURCE-DOCUMENTATION-FACT",
                        "f20_status": "UNKNOWN",
                    }
                )
    return props


def parse_action_types() -> list[dict]:
    types = [
        "raAction",
        "combinedAction",
        "linkAction",
        "hmiAction",
    ]
    trigger_events = [
        "actionEvent",
        "focusEvent",
        "multimediaInfoEvent",
        "notificationIconEvent",
        "popupEvent",
        "statusbarEvent",
    ]
    actions = []
    for t in types:
        actions.append(
            {
                "xml_type": t,
                "description_source": "docs/rhmi-resources.md;docs/rhmi-events.md",
                "wire_callbacks": ["rhmi_onActionEvent"] if t != "hmiAction" else [],
                "typical_phone_response": ["rhmi_setData", "rhmi_ackActionEvent"],
                "evidence": "SOURCE-DOCUMENTATION-FACT",
                "f20_status": "UNKNOWN",
            }
        )
    for te in trigger_events:
        actions.append(
            {
                "xml_type": te,
                "description_source": "docs/rhmi-events.md",
                "wire_methods": ["rhmi_triggerEvent", "rhmi_triggerHMIEvent"],
                "evidence": "SOURCE-DOCUMENTATION-FACT",
                "f20_status": "UNKNOWN",
            }
        )
    return actions


def parse_model_types() -> list[dict]:
    types = [
        "raIntModel",
        "raDataModel",
        "raListModel",
        "raImageModel",
        "raGaugeModel",
        "imageIdModel",
        "textIdModel",
        "formatDataModel",
    ]
    return [
        {
            "xml_model_type": t,
            "update_method": "rhmi_setData",
            "source": "docs/rhmi-resources.md",
            "evidence": "SOURCE-DOCUMENTATION-FACT",
            "f20_status": "UNKNOWN",
        }
        for t in types
    ]


def yaml_dump(obj) -> str:
    import yaml  # type: ignore

    return yaml.safe_dump(obj, sort_keys=False, allow_unicode=True, width=120)


def main() -> None:
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)
    bca_meta = git_meta(BCA)
    kit_meta = git_meta(KIT_ETCH.parent.parent)

    doc_rows = docs_inventory()
    aidl_rows = aidl_inventory()
    etch_methods = parse_etch_methods(KIT_ETCH)
    mentions = bca_method_mentions()
    for cmd in etch_methods:
        docs = mentions.get(cmd["name"], [])
        if docs:
            cmd["source"]["documentation"] = docs
            if cmd["evidence"] == "SOURCE-CODE-FACT":
                cmd["evidence"] = "SOURCE-DOCUMENTATION-FACT" if docs else "SOURCE-CODE-FACT"
        if not docs:
            cmd["evidence"] = "SOURCE-CODE-FACT"

    # Document-only methods mentioned in BCA but not in our etch parse (speech.md typos)
    for extra in ("rhmi_triggerHMIEvent", "rhmi_setModel"):
        if not any(c["name"] == extra for c in etch_methods):
            etch_methods.append(
                {
                    "name": extra,
                    "domain": "RHMI",
                    "type": "method",
                    "direction": "phone_to_hu",
                    "parameters_raw": [],
                    "source": {"documentation": mentions.get(extra, []), "source_code": []},
                    "f20_status": "UNKNOWN",
                    "evidence": "SOURCE-DOCUMENTATION-FACT",
                    "note": "Named in BMWConnectedAnalysis speech.md; verify against Kit Etch revision",
                }
            )

    snapshot = {
        "snapshot_date": date.today().isoformat(),
        "upstream": bca_meta,
        "idrive_connect_kit": kit_meta,
        "documentation_files": len(doc_rows),
        "aidl_files": len(aidl_rows),
        "documentation": doc_rows,
        "aidl": aidl_rows,
    }

    (AUDIT_DIR / "source-snapshot.json").write_text(json.dumps(snapshot, indent=2), encoding="utf-8")

    inv = {
        "schema_version": "1",
        "generated": date.today().isoformat(),
        "upstream_commit": bca_meta.get("commit"),
        "etch_source": "IDriveConnectKit/idriveconnectkit-etch/BMWRemoting.etch",
        "commands": sorted(etch_methods, key=lambda c: c["name"]),
    }
    (AUDIT_DIR / "command-inventory.yaml").write_text(yaml_dump(inv), encoding="utf-8")

    (AUDIT_DIR / "event-inventory.yaml").write_text(
        yaml_dump(
            {
                "received_hmi_events": parse_hmi_events_table(),
                "event_parameters": parse_event_params_table(),
                "triggerable_description_events": [
                    "actionEvent",
                    "focusEvent",
                    "multimediaInfoEvent",
                    "notificationIconEvent",
                    "popupEvent",
                    "statusbarEvent",
                ],
            }
        ),
        encoding="utf-8",
    )

    (AUDIT_DIR / "property-inventory.yaml").write_text(
        yaml_dump({"rhmi_component_properties": parse_properties_table()}),
        encoding="utf-8",
    )

    (AUDIT_DIR / "model-inventory.yaml").write_text(
        yaml_dump({"description_model_types": parse_model_types()}),
        encoding="utf-8",
    )

    (AUDIT_DIR / "action-inventory.yaml").write_text(
        yaml_dump({"description_actions_and_events": parse_action_types()}),
        encoding="utf-8",
    )

    stats = {
        "documentation_pages": len(doc_rows),
        "aidl_files": len(aidl_rows),
        "etch_commands": len(etch_methods),
        "received_hmi_events": len(parse_hmi_events_table()),
        "event_parameters": len(parse_event_params_table()),
        "properties": len(parse_properties_table()),
    }
    (AUDIT_DIR / "inventory-stats.json").write_text(json.dumps(stats, indent=2), encoding="utf-8")
    print(json.dumps(stats, indent=2))


if __name__ == "__main__":
    main()