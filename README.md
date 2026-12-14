# League of Legends Helpdesk Agent

## Mục tiêu và phạm vi

Rift Support là helpdesk giả lập cho *League of Legends*. Agent hỗ trợ năm nhóm: phân tích meta, gợi ý lên đồ theo trận, khuyến mãi, skin đang sale, và trạng thái giao dịch. Các knowledge pack `meta/`, `builds/`, `shop/` là snapshot có giới hạn thời gian/coverage; agent phải nêu thiếu dữ liệu thay vì đoán. Thông tin đơn hàng và xác thực dưới đây hoàn toàn giả lập.

## Luồng hội thoại

1. CLI giới thiệu Rift Support và yêu cầu Riot ID demo cùng mã demo.
2. Người dùng có thể đăng nhập hoặc tạo tài khoản trong CLI. Khi tạo tài khoản, người dùng tự nhập mật khẩu hai lần; mật khẩu được hash trước khi lưu và không gửi cho LLM. Mỗi tài khoản mới nhận 10.000 RP.
3. Agent đưa menu 5 nhóm và nhận câu hỏi tự nhiên.
4. Với câu hỏi giao dịch, agent gọi `lookup_my_orders` để liệt kê đơn thuộc Riot ID đã đăng nhập; người dùng không cần biết trước mã đơn. Nếu cần chi tiết, agent có thể tra `lookup_order`, hàm này chỉ trả đơn thuộc caller hiện tại.
5. Với meta/build/shop, agent gọi `search_helpdesk_knowledge` hoặc `lookup_available_skins`; các hàm đọc trực tiếp snapshot hiện tại mỗi lần gọi, không giữ bản sao trong code.
6. Agent dừng khi vượt 5 tool calls hoặc phát hiện call lặp. Ngoài năm phạm vi, hoặc khi dữ liệu thiếu/cũ/partial, agent nói rõ giới hạn và hỏi thêm thay vì tạo lời khuyên gây hiểu lầm.

## Đăng nhập demo

Không nhập Riot password, mã MFA, email hoặc credential thật. Đây chưa phải tích hợp Riot OAuth và không xác thực tài khoản Riot thật. Tài khoản demo công khai trong `data/accounts.json`:

Các tài khoản demo cũ có thể đăng nhập bằng mã demo đã được phát trước đây. Tài khoản mới dùng mật khẩu do người dùng tự đặt.

Các đơn giả lập được gắn với ba tài khoản này trong `data/lookup_order.json`. Khi đăng nhập, người dùng có thể hỏi “Đơn hàng của tôi thế nào?” để agent liệt kê đơn và mã tương ứng.

## Chạy agent

Cần Python 3.10+ và provider tương thích OpenAI Chat Completions. Chọn provider, model, base URL và API key trong `.env`. Tạo file này từ mẫu:

```powershell
Copy-Item .env.example .env
notepad .env
```

Sửa các giá trị `LLM_PROVIDER`, `LLM_BASE_URL`, `LLM_MODEL`, `LLM_API_MODE`, `LLM_API_KEY` theo nhà cung cấp của bạn. Với cấu hình HCMUS API Fit:

```dotenv
LLM_PROVIDER=my-provider
LLM_BASE_URL=https://api-fit.hcmus.edu.vn/v1
LLM_MODEL=Qwen-27B
LLM_API_MODE=chat_completions
LLM_API_KEY=your-provider-api-key
```

Sau đó cài và chạy từ thư mục gốc:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
$env:PYTHONPATH = "src"
python -m helpdesk
```

`LLM_API_MODE=chat_completions` gọi endpoint tương thích `/chat/completions`. Chỉ đặt `responses` nếu provider hỗ trợ Responses API. Không commit `.env` hay API key.

## Tool calling

JSON Schemas cho Responses API ở `src/helpdesk/tool_schemas.py`; implementation và dispatcher có kiểm tra caller ở `src/helpdesk/agent.py` và `src/helpdesk/tools.py`.

- `lookup_my_orders()` nhận identity từ session ứng dụng, không nhận identity do model tự chọn.
- `lookup_order(order_id, authenticated_player_tag)` được giới hạn theo caller.
- `create_account(player_tag, password)` được gọi cục bộ từ CLI; mật khẩu được hash và không nằm trong tool schema gửi cho LLM.
- `get_balance()` tra ví của caller; `purchase_skin(skin_name)` kiểm tra giá snapshot, số dư, trừ RP và ghi đơn trong tool.
- `lookup_available_skins(champion)` đọc `shop/snapshot.json`. Snapshot hiện không có champion đã xác minh nên báo rõ khi không thể lọc thay vì suy đoán.
- `search_helpdesk_knowledge(category, champion, role)` đọc `meta/`, `builds/` hoặc `shop/` trực tiếp; trường champion/role có thể thiếu tùy cấu trúc snapshot.

Function calling là vòng lặp ứng dụng: gửi schemas cho model, nhận function call, thực thi hàm cục bộ, rồi trả JSON output về model. Không giao cho LLM quyền sửa dữ liệu hoặc chọn account identity.
