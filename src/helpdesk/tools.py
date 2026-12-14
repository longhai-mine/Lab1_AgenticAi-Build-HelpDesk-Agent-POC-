"""Read-only JSON lookup tools exposed to the helpdesk LLM."""

import json
from pathlib import Path
from typing import Any


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data"
SHOP_SNAPSHOT_PATH = PROJECT_ROOT / "shop" / "snapshot.json"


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
    """Search the Rotations.lol sale snapshot, optionally by champion.

    This is a dated, partial third-party snapshot, not live Riot store data.
    Champion filtering is unavailable while the snapshot has no verified
    champion field; the function reports that limitation rather than guessing
    a champion from a skin's name.
    """
    with SHOP_SNAPSHOT_PATH.open(encoding="utf-8") as file:
        data = json.load(file)
    items = data.get("items", [])

    if champion and champion.strip():
        normalized_champion = champion.strip().casefold()
        known_champions = [item.get("champion") for item in items if item.get("champion")]
        if not known_champions:
            return {
                "found": False,
                "filter_status": "unsupported_by_snapshot",
                "message": (
                    "Snapshot không có trường champion đã xác minh; không thể lọc "
                    "đáng tin cậy theo tướng. Hãy hỏi tên skin hoặc kiểm tra nguồn live."
                ),
                "captured_at": data.get("metadata", {}).get("captured_at"),
                "source_url": data.get("metadata", {}).get("source_url"),
            }
        items = [
            item for item in items
            if (item.get("champion") or "").casefold() == normalized_champion
        ]

    return {
        "found": bool(items),
        "captured_at": data.get("metadata", {}).get("captured_at"),
        "coverage": data.get("metadata", {}).get("coverage"),
        "source_url": data.get("metadata", {}).get("source_url"),
        "freshness_note": "Đây là snapshot theo thời điểm, không phải trạng thái cửa hàng live.",
        "filter": {"champion": champion.strip() if champion and champion.strip() else None},
        "count": len(items),
        "items": items,
    }
