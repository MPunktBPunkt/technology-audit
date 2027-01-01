"""Shared Etch pin paths for SAS audit tools (portable defaults)."""
from __future__ import annotations

import os
from pathlib import Path

AUDIT = Path(__file__).resolve().parents[1]
INV = Path(__file__).resolve().parents[2] / "bmw-etch-service-inventory-2027-01/etch-service-inventory.json"
PINNED_ETCH = AUDIT / "pinned" / "BMWRemoting.sas.etch"
SERVICE = "SAS"
EXPECTED_SYMBOL_COUNT = 5


def etch_source_for_build() -> Path:
    override = os.environ.get("IDRIVE_CONNECT_KIT_ETCH", "").strip()
    if override:
        p = Path(override)
        if p.is_file():
            return p
    return PINNED_ETCH


def optional_live_kit_etch() -> Path | None:
    override = os.environ.get("IDRIVE_CONNECT_KIT_ETCH", "").strip()
    if override:
        p = Path(override)
        return p if p.is_file() else None
    local = Path("/home/martin/projects/IDriveConnectKit/idriveconnectkit-etch/BMWRemoting.etch")
    return local if local.is_file() else None