"""Read-only JSON lookup tools exposed to the helpdesk LLM."""

import json
from pathlib import Path
from typing import Any


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data"


def _read_json(filename: str) -> dict[str, Any]:
    path = DATA_DIR / filename
    with path.open(encoding="utf-8") as file:
        return json.load(file)


def lookup_order(order_id: str) -> dict[str, Any]:
    """Look up a fictional RP/skin purchase by its exact order ID.

    Returns a matching order with payment and delivery status, or a not-found
    result. Only fake data from data/lookup_order.json is queried.
    """
    normalized_id = order_id.strip().upper()
    if not normalized_id:
        return {"found": False, "error": "order_id is required"}

    data = _read_json("lookup_order.json")
    for order in data.get("orders", []):
        if order.get("order_id", "").upper() == normalized_id:
            return {"found": True, "order": order}
    return {"found": False, "order_id": normalized_id}


def lookup_available_skins(champion: str | None = None) -> dict[str, Any]:
    """List skins currently marked available in the fictional JSON catalog.

    Optionally filters by champion name, case-insensitively. This is a read-only
    educational snapshot, not live Riot store data.
    """
    data = _read_json("lookup_available_skins.json")
    skins = [skin for skin in data.get("skins", []) if skin.get("available") is True]

    if champion and champion.strip():
        normalized_champion = champion.strip().casefold()
        skins = [
            skin for skin in skins
            if skin.get("champion", "").casefold() == normalized_champion
        ]

    return {
        "captured_at": data.get("captured_at"),
        "source": data.get("source"),
        "filter": {"champion": champion.strip() if champion and champion.strip() else None},
        "count": len(skins),
        "skins": skins,
    }
