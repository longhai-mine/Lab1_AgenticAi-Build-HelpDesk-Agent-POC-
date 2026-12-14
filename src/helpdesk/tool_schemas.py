"""Function-tool schemas compatible with OpenAI's Responses API format."""

TOOL_SCHEMAS = [
    {
        "type": "function",
        "name": "lookup_order",
        "description": (
            "Tra đơn mua RP hoặc skin trong dữ liệu giả lập bằng mã order_id. "
            "Trả trạng thái thanh toán và giao vật phẩm; không dùng để sửa đơn."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "order_id": {
                    "type": "string",
                    "description": "Mã đơn hàng, ví dụ ORD-2026-1002.",
                }
            },
            "required": ["order_id"],
            "additionalProperties": False,
        },
        "strict": True,
    },
    {
        "type": "function",
        "name": "lookup_available_skins",
        "description": (
            "Tra các skin trong snapshot sale Rotations.lol có thời điểm và độ bao phủ giới hạn. "
            "Lọc theo tướng chỉ khả dụng nếu snapshot có trường champion đã xác minh; "
            "không suy đoán tướng từ tên skin. Không phải trạng thái cửa hàng live."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "champion": {
                    "type": ["string", "null"],
                    "description": "Tên tướng để lọc, ví dụ Ahri; null để liệt kê tất cả.",
                }
            },
            "required": ["champion"],
            "additionalProperties": False,
        },
        "strict": True,
    },
]
