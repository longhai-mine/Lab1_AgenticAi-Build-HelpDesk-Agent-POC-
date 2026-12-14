"""Function-tool schemas compatible with the OpenAI Responses API."""

TOOL_SCHEMAS = [
    {"type": "function", "name": "create_account", "description": "Tạo tài khoản demo mới với ví mặc định 10000 RP.", "parameters": {"type": "object", "properties": {"player_tag": {"type": "string"}}, "required": ["player_tag"], "additionalProperties": False}, "strict": True},
    {"type": "function", "name": "get_balance", "description": "Tra số dư ví RP của tài khoản đang đăng nhập.", "parameters": {"type": "object", "properties": {}, "required": [], "additionalProperties": False}, "strict": True},
    {"type": "function", "name": "purchase_skin", "description": "Mua skin theo đúng giá trong snapshot; tool xác thực giá, số dư, ghi nợ và tạo đơn. Chỉ gọi sau khi người dùng xác nhận tên và giá.", "parameters": {"type": "object", "properties": {"skin_name": {"type": "string"}}, "required": ["skin_name"], "additionalProperties": False}, "strict": True},
    {
        "type": "function", "name": "lookup_my_orders",
        "description": "Liệt kê đơn của tài khoản đã xác thực; không cần người chơi nhớ order ID.",
        "parameters": {"type": "object", "properties": {}, "required": [], "additionalProperties": False},
        "strict": True,
    },
    {
        "type": "function", "name": "lookup_order",
        "description": "Tra trạng thái đơn theo ID, chỉ trong phạm vi tài khoản đã xác thực.",
        "parameters": {"type": "object", "properties": {"order_id": {"type": "string"}}, "required": ["order_id"], "additionalProperties": False},
        "strict": True,
    },
    {
        "type": "function", "name": "lookup_available_skins",
        "description": "Tra snapshot sale Rotations.lol có thời điểm và coverage giới hạn; không phải dữ liệu live.",
        "parameters": {"type": "object", "properties": {"champion": {"type": ["string", "null"]}}, "required": ["champion"], "additionalProperties": False},
        "strict": True,
    },
    {
        "type": "function", "name": "search_helpdesk_knowledge",
        "description": "Tra knowledge snapshot meta/build/shop trong repo, không tự suy diễn bản ghi không có.",
        "parameters": {
            "type": "object",
            "properties": {
                "category": {"type": "string", "enum": ["meta", "builds", "shop"]},
                "champion": {"type": ["string", "null"]},
                "role": {"type": ["string", "null"]},
            },
            "required": ["category", "champion", "role"],
            "additionalProperties": False,
        },
        "strict": True,
    },
]
