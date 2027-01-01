#!/usr/bin/env python3
"""Regenerate cds-capability-matrix.json and CDS-CAPABILITY-MATRIX.md (subset tables)."""
from __future__ import annotations

import json
from pathlib import Path

AUDIT = Path(__file__).resolve().parents[1]
IDRIVELAB = Path("/home/martin/projects/idrivelab")
CATALOG = IDRIVELAB / "docs/examples/cds-property-catalog.json"
SIM_IDENTS = Path("/home/martin/projects/idrivesim/fixtures/bmw/f20-hs/cds_property_idents.json")
GAUGE_CDS = Path("/home/martin/projects/Gauge-App-for-NBTEvo-and-EntryNav2/docs/EntryNav2/CDS.md")


def load_gauge_props() -> set[str]:
    props: set[str] = set()
    if not GAUGE_CDS.is_file():
        return props
    for line in GAUGE_CDS.read_text().splitlines():
        if "| `" not in line:
            continue
        part = line.split("|")[1].strip().strip("`")
        if "." in part:
            props.add(part)
    return props


def main() -> None:
    catalog = json.loads(CATALOG.read_text())
    sim = json.loads(SIM_IDENTS.read_text())["idents"]
    gauge = load_gauge_props()
    aaidrive_hits = set(
        json.loads((AUDIT / "aaidrive-property-hits.json").read_text())
    )

    car_telemetry_map = {
        "engine.RPMSpeed": "rpm",
        "driving.speedActual": "speedKmh",
        "driving.gear": "gearCode",
        "engine.torque": "torqueNm",
        "driving.acceleration": "accelLong/Lat",
        "driving.odometer": "odometerKm",
        "navigation.GPSPosition": "gpsLat/Lon",
        "sensors.fuel": "tankLiters/rangeKm",
        "driving.averageConsumption": "consumption1/2 L100",
        "engine.consumption": "consumptionRaw",
    }
    snapshot_map = {
        "driving.speedDisplayed": "speedDisplayedKmh",
        "driving.averageSpeed": "averageSpeedKmh",
        "driving.mode": "drivingModeCode",
        "driving.acceleratorPedal": "acceleratorPedalPercent",
        "engine.temperature": "engineTempC/oilTempC",
    }
    fahrer = {r["property"]: r for r in json.loads((AUDIT / "fahrerprofil-cds-rows.json").read_text())}

    breakdown: dict[str, int] = {}
    rows = []
    for p in catalog["properties"]:
        name = p["propertyName"]
        domain = name.split(".", 1)[0]
        ms = p.get("measuredSource")
        outcome = p.get("measuredOutcome") or "OPEN"
        mc = p.get("measuredClass") or "OPEN"
        if ms and outcome == "RESPONSE":
            if mc == "VALUE":
                f20 = "F20-MEASURED"
            elif mc == "ERROR":
                f20 = "F20-ERROR-RESPONSE"
            elif mc == "SENTINEL":
                f20 = "F20-SENTINEL"
            elif mc == "EMPTY":
                f20 = "F20-EMPTY-RESPONSE"
            else:
                f20 = "UNKNOWN"
        elif outcome == "OPEN":
            f20 = "OPEN"
            mc = "OPEN"
        else:
            f20 = "UNKNOWN"
        breakdown[mc] = breakdown.get(mc, 0) + 1
        ct = car_telemetry_map.get(name) or snapshot_map.get(name) or "NOT_FOUND"
        fp = "YES" if name in fahrer else "NO"
        aa = "IMPLEMENTED" if p.get("aaidriveCarInfoUi") else "NOT_FOUND"
        other = "DOCUMENTED" if name in gauge else "NOT_FOUND"
        idl = "WIRE_DECODE+PROBE" if ms else "CATALOG"
        if name in sim:
            sim_col = "F20_FIELD_CATALOG"
        elif f20 in (
            "F20-MEASURED",
            "F20-SENTINEL",
            "F20-ERROR-RESPONSE",
            "F20-EMPTY-RESPONSE",
        ):
            sim_col = "REPLAY_CAPABLE"
        else:
            sim_col = "NOT_IN_F20_FIXTURE"
        rows.append(
            {
                "ident": p.get("ident"),
                "property": name,
                "domain": domain,
                "type": "UNKNOWN",
                "unit": "UNKNOWN",
                "read": "DOCUMENTED",
                "subscribe": "DOCUMENTED",
                "bimmergestalt": "DOCUMENTED",
                "aaidrive": aa,
                "other_repo": other,
                "idrivelab": idl,
                "f20": f20,
                "car_telemetry": ct,
                "fahrerprofil": fp,
                "idrivesim": sim_col,
                "measured_class": p.get("measuredClass"),
            }
        )

    wire_response = sum(
        1
        for r in rows
        if r["f20"]
        in (
            "F20-MEASURED",
            "F20-ERROR-RESPONSE",
            "F20-SENTINEL",
            "F20-EMPTY-RESPONSE",
        )
    )
    value_measured = sum(1 for r in rows if r["f20"] == "F20-MEASURED")
    payload = {
        "schema": "technology-audit.cds-capability-matrix.v1",
        "catalog_ref": "iDriveLab docs/examples/cds-property-catalog.json",
        "row_count": len(rows),
        "summary": {
            "catalog_properties": len(rows),
            "f20_wire_response": wire_response,
            "f20_value_measured": value_measured,
            "measured_class_breakdown": breakdown,
        },
        "rows": rows,
    }
    (AUDIT / "cds-capability-matrix.json").write_text(json.dumps(payload, indent=2) + "\n")
    stats = {
        "catalog_properties_kit_derived": len(rows),
        "idrivelab_f20_wire_response_subset": wire_response,
        "idrivelab_f20_value_measured": value_measured,
        "idrivelab_matrix_open_only": breakdown.get("OPEN", 0),
        "measured_class_breakdown": breakdown,
    }
    prev = json.loads((AUDIT / "inventory-stats.json").read_text())
    prev.pop("idrivelab_f20_measured_subset", None)
    (AUDIT / "inventory-stats.json").write_text(
        json.dumps({**prev, **stats}, indent=2) + "\n"
    )
    print(
        f"Wrote {len(rows)} rows; wire_response={wire_response} value_measured={value_measured}"
    )


if __name__ == "__main__":
    main()