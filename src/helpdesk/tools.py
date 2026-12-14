"""Read-only JSON lookup tools exposed to the helpdesk LLM."""

import json
import hashlib
import secrets
import threading
import uuid
import hmac
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data"
SHOP_SNAPSHOT_PATH = PROJECT_ROOT / "shop" / "snapshot.json"
ACCOUNT_PATH = DATA_DIR / "accounts.json"
STATE_LOCK = threading.Lock()


def _read_json(filename: str) -> dict[str, Any]:
    path = DATA_DIR / filename
    with path.open(encoding="utf-8") as file:
        return json.load(file)


def _save_accounts(data: dict[str, Any]) -> None:
    temporary = ACCOUNT_PATH.with_suffix(".tmp")
    with temporary.open("w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)
        file.write("\n")
    temporary.replace(ACCOUNT_PATH)


def create_account(player_tag: str, password: str) -> dict[str, Any]:
    tag = player_tag.strip()
    if not tag or "#" not in tag:
        return {"created": False, "error": "Riot ID demo cần có dạng Tên#Tag."}
    if len(password) < 8:
        return {"created": False, "error": "Mật khẩu demo cần ít nhất 8 ký tự."}
    with STATE_LOCK:
        data = _read_json("accounts.json")
        if any(a["player_tag"].casefold() == tag.casefold() for a in data["accounts"]):
            return {"created": False, "error": "Riot ID này đã đăng ký."}
        salt = secrets.token_bytes(16)
        password_hash = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 310000).hex()
        data["accounts"].append({"player_tag": tag, "password_salt": salt.hex(), "password_hash": password_hash, "balance_rp": 10000})
        _save_accounts(data)
    return {"created": True, "player_tag": tag, "balance_rp": 10000, "currency": "RP"}


def get_balance(player_tag: str) -> dict[str, Any]:
    with ACCOUNT_PATH.open(encoding="utf-8") as file:
        accounts = json.load(file)["accounts"]
    account = next((a for a in accounts if a["player_tag"].casefold() == player_tag.casefold()), None)
    return {"found": bool(account), "balance_rp": account.get("balance_rp", 10000) if account else None, "currency": "RP"}


def purchase_skin(player_tag: str, skin_name: str) -> dict[str, Any]:
    with SHOP_SNAPSHOT_PATH.open(encoding="utf-8") as file:
        shop = json.load(file)
    matches = [i for i in shop.get("items", []) if i.get("name", "").casefold() == skin_name.strip().casefold()]
    if len(matches) != 1:
        return {"purchased": False, "error": "skin_not_found_or_ambiguous", "matches": [i.get("name") for i in matches]}
    item = matches[0]
    price = item.get("sale_price_rp") or item.get("displayed_price_rp")
    if not isinstance(price, int) or price <= 0:
        return {"purchased": False, "error": "verified_rp_price_unavailable", "skin": item["name"]}
    with STATE_LOCK:
        data = _read_json("accounts.json")
        account = next((a for a in data["accounts"] if a["player_tag"].casefold() == player_tag.casefold()), None)
        if not account:
            return {"purchased": False, "error": "account_not_found"}
        balance = account.get("balance_rp", 10000)
        if balance < price:
            return {"purchased": False, "error": "insufficient_balance", "price_rp": price, "balance_rp": balance}
        order = {"order_id": "ORD-" + uuid.uuid4().hex[:10].upper(), "player_tag": account["player_tag"], "item_type": "skin", "item_name": item["name"], "amount_rp": price, "payment_status": "paid", "delivery_status": "delivered", "placed_at": datetime.now(timezone.utc).isoformat()}
        account["balance_rp"] = balance - price
        account.setdefault("orders", []).append(order)
        _save_accounts(data)
    return {"purchased": True, "order": order, "balance_rp": account["balance_rp"], "currency": "RP"}


def authenticate_player(player_tag: str, password: str) -> dict[str, Any]:
    """Validate a fictional demo account; never use real Riot credentials."""
    tag = player_tag.strip().casefold()
    with ACCOUNT_PATH.open(encoding="utf-8") as file:
        accounts = json.load(file).get("accounts", [])
    for account in accounts:
        if account.get("player_tag", "").casefold() != tag:
            continue
        if account.get("password_hash"):
            candidate = hashlib.pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(account["password_salt"]), 310000).hex()
            valid = hmac.compare_digest(candidate, account["password_hash"])
        else:
            valid = account.get("demo_code") == password
        if valid:
            return {"authenticated": True, "player_tag": account["player_tag"]}
    return {"authenticated": False, "message": "Thông tin đăng nhập demo không hợp lệ."}


def lookup_my_orders(authenticated_player_tag: str) -> dict[str, Any]:
    """List only the signed-in player's fictional orders, so they need no order ID."""
    tag = authenticated_player_tag.strip().casefold()
    if not tag:
        return {"authenticated": False, "orders": []}
    data = _read_json("lookup_order.json")
    orders = [o for o in data.get("orders", []) if o.get("player_tag", "").casefold() == tag]
    with ACCOUNT_PATH.open(encoding="utf-8") as file:
        accounts = json.load(file).get("accounts", [])
    account = next((a for a in accounts if a.get("player_tag", "").casefold() == tag), None)
    orders.extend((account or {}).get("orders", []))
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
    with ACCOUNT_PATH.open(encoding="utf-8") as file:
        accounts = json.load(file).get("accounts", [])
    account = next((a for a in accounts if a.get("player_tag", "").casefold() == player_tag), None)
    for order in (account or {}).get("orders", []):
        if order.get("order_id", "").upper() == normalized_id:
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
    """Return only compact matching records from repository knowledge snapshots."""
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
    if category == "builds" and not champion:
        return {"found": False, "error": "champion_required", "message": "Cần biết tướng để tra snapshot gọn và chính xác."}
    if champion:
        name = champion.strip().casefold()
        rows = [row for row in rows if name == str(row.get("champion") or row.get("name") or "").casefold()]
    if role:
        normalized_role = role.strip().casefold()
        aliases = {"jungle": "jng", "middle": "mid", "bottom": "bot", "support": "sup"}
        normalized_role = aliases.get(normalized_role, normalized_role)
        rows = [row for row in rows if aliases.get(str(row.get("role") or "").casefold(), str(row.get("role") or "").casefold()) == normalized_role]
    if category == "builds" and not role:
        return {"found": False, "error": "role_required", "message": "Cần biết vị trí để tra build đúng champion-role."}
    if category == "builds":
        rows = [{**row, "game_examples": row.get("game_examples", [])[:5]} for row in rows]
    if category == "meta" and not champion and role:
        tier_order = {"S+": 0, "S": 1, "S-": 2, "A+": 3, "A": 4, "A-": 5, "B+": 6, "B": 7, "B-": 8}
        rows.sort(key=lambda row: (tier_order.get(row.get("tier"), 99), -(row.get("win_rate_percent") or 0)))
    return {
        "found": bool(rows),
        "category": category,
        "captured_at": data.get("metadata", {}).get("captured_at"),
        "coverage": data.get("metadata", {}).get("coverage"),
        "count": len(rows),
        "records": rows[:3] if category != "shop" else rows[:20],
        "source": "Repository knowledge snapshot; see the category README for limitations.",
    }
