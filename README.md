# League of Legends Helpdesk Agent

## Doanh nghiệp giả lập

**Rift Support** là đội ngũ hỗ trợ người chơi của một doanh nghiệp giả lập cung cấp dịch vụ cộng đồng và hỗ trợ giao dịch cho *League of Legends*. Đây là dự án học tập; dữ liệu cửa hàng và giao dịch là JSON giả lập, không phản ánh thông tin trực tiếp từ Riot Games.

## Năm loại câu hỏi hỗ trợ

1. **Phân tích meta tướng:** Tướng nào đang hiệu quả theo vị trí và phiên bản? Xem knowledge pack trong `meta/`.
2. **Gợi ý lên đồ:** Nên chọn trang bị nào cho tướng và trận đấu cụ thể? Xem `builds/`.
3. **Khuyến mãi cửa hàng:** Hiện có ưu đãi nào? Xem snapshot `shop/`.
4. **Skin có thể mua:** Những skin nào đang sale, có thể lọc theo tướng? Xem `shop/`.
5. **Sự cố giao dịch:** Đơn mua RP hoặc skin có trạng thái thanh toán/giao vật phẩm thế nào? Dùng `lookup_order`.

## Hai tool tra cứu

- **`lookup_order(order_id)`**: Đọc `data/lookup_order.json`, tra sản phẩm, trạng thái thanh toán và trạng thái giao vật phẩm bằng mã đơn.
- **`lookup_available_skins(champion=None)`**: Tra snapshot sale tại `shop/snapshot.json`. Snapshot hiện không có trường champion được xác minh nên tool sẽ báo chưa thể lọc theo tướng thay vì đoán từ tên skin.

Hai tool chỉ đọc dữ liệu. Đơn hàng là JSON giả lập; dữ liệu sale lấy từ snapshot Rotations.lol có timestamp và coverage giới hạn, không phải trạng thái live hay catalog đầy đủ của Riot.

## Cách LLM gọi tool

Định nghĩa JSON Schema cho function calling nằm trong `src/helpdesk/tool_schemas.py`; hàm thực thi nằm trong `src/helpdesk/tools.py`. Khi gửi request đến model, truyền `TOOL_SCHEMAS` vào trường tools. Khi model trả function call, ứng dụng gọi hàm tương ứng rồi gửi JSON kết quả lại cho model như tool output.

Ví dụ dispatcher nối tên tool do model trả về với hàm Python:

```python
import json

from helpdesk import lookup_available_skins, lookup_order
from helpdesk.tool_schemas import TOOL_SCHEMAS

TOOL_FUNCTIONS = {
    "lookup_order": lookup_order,
    "lookup_available_skins": lookup_available_skins,
}

def run_model_tool_call(name: str, arguments_json: str) -> str:
    """Thực thi function call của model và trả kết quả JSON cho model."""
    function = TOOL_FUNCTIONS.get(name)
    if function is None:
        return json.dumps({"error": f"Unknown tool: {name}"}, ensure_ascii=False)

    arguments = json.loads(arguments_json)
    result = function(**arguments)
    return json.dumps(result, ensure_ascii=False)
```

Chạy từ thư mục gốc repo để `src` nằm trong import path:

```powershell
$env:PYTHONPATH = "src"
python
```

Ví dụ gọi trực tiếp trong Python:

```python
lookup_order("ORD-2026-1002")
lookup_available_skins("Ahri")
```

Model chỉ chọn tool và tạo đối số; ứng dụng mới thực sự gọi hàm và gửi kết quả lại cho model. Không cho model sửa file JSON. Dữ liệu giao dịch và cửa hàng trong repo đều là dữ liệu học tập giả lập.
