"""Read-only JSON lookup tools exposed to the helpdesk LLM."""

import json
from pathlib import Path
from typing import Any


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data"
SHOP_SNAPSHOT_PATH = PROJECT_ROOT / "shop" / "snapshot.json"
ACCOUNT_PATH = DATA_DIR / "accounts.json"


def _read_json(filename: str) -> dict[str, Any]:
    path = DATA_DIR / filename
    with path.open(encoding="utf-8") as file:
        return json.load(file)


def authenticate_player(player_tag: str, demo_code: str) -> dict[str, Any]:
    """Validate a fictional demo account; never use real Riot credentials."""
    tag = player_tag.strip().casefold()
    with ACCOUNT_PATH.open(encoding="utf-8") as file:
        accounts = json.load(file).get("accounts", [])
    for account in accounts:
        if account.get("player_tag", "").casefold() == tag and account.get("demo_code") == demo_code:
            return {"authenticated": True, "player_tag": account["player_tag"]}
    return {"authenticated": False, "message": "Thông tin đăng nhập demo không hợp lệ."}


def lookup_my_orders(authenticated_player_tag: str) -> dict[str, Any]:
    """List only the signed-in player's fictional orders, so they need no order ID."""
    tag = authenticated_player_tag.strip().casefold()
    if not tag:
        return {"authenticated": False, "orders": []}
    data = _read_json("lookup_order.json")
    orders = [o for o in data.get("orders", []) if o.get("player_tag", "").casefold() == tag]
    return {"authenticated": True, "count": len(orders), "orders": orders}


def lookup_order(order_id: str, authenticated_player_tag: str) -> dict[str, Any]:
    """Look up a fictional RP/skin purchase by its exact order ID.

    Returns a matching order with payment and delivery status, or a not-found
    result. Only fake data from data/lookup_order.json is queried.
    """
    normalized_id = order_id.strip().upper()
    player_tag = authenticated_player_tag.strip().casefold()
    if not normalized_id:
        return {"found": False, "error": "order_id is required"}
    if not player_tag:
        return {"found": False, "error": "authentication_required"}

    data = _read_json("lookup_order.json")
    for order in data.get("orders", []):
        if (order.get("order_id", "").upper() == normalized_id
                and order.get("player_tag", "").casefold() == player_tag):
            return {"found": True, "order": order}
    return {"found": False, "message": "Không tìm thấy đơn thuộc tài khoản đã đăng nhập."}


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


def search_helpdesk_knowledge(category: str, champion: str | None = None, role: str | None = None) -> dict[str, Any]:
    """Read the existing meta/build/shop knowledge packs without copying their data."""
    paths = {
        "meta": PROJECT_ROOT / "meta" / "snapshot.json",
        "builds": PROJECT_ROOT / "builds" / "snapshot.json",
        "shop": SHOP_SNAPSHOT_PATH,
    }
    path = paths.get(category)
    if path is None:
        return {"found": False, "error": "unsupported_category"}
    with path.open(encoding="utf-8") as file:
        data = json.load(file)

    rows = data.get("champions", data.get("items", []))
    if champion:
        name = champion.strip().casefold()
        rows = [row for row in rows if name in str(row.get("champion") or row.get("name") or "").casefold()]
    if role:
        normalized_role = role.strip().casefold()
        rows = [row for row in rows if str(row.get("role") or "").casefold() == normalized_role]
    return {
        "found": bool(rows),
        "category": category,
        "captured_at": data.get("metadata", {}).get("captured_at"),
        "coverage": data.get("metadata", {}).get("coverage"),
        "count": len(rows),
        "records": rows[:30],
        "source": "Repository knowledge snapshot; see the category README for limitations.",
    }
