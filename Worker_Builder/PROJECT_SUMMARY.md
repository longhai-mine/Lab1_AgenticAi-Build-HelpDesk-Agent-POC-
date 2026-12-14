# Project summary

## Mục tiêu

Xây dựng một Helpdesk Agent tối thiểu cho người chơi *League of Legends*, theo các bài lab. Agent hướng tới phân loại câu hỏi, tra cứu dữ liệu giả lập, và trả lời có kiểm soát. Phần đầu tiên được giao riêng là nghiên cứu và phân tích meta game hiện tại từ Lolalytics.

## Doanh nghiệp và use case đã thống nhất

Doanh nghiệp hư cấu: **Rift Support**, đội ngũ hỗ trợ người chơi và giao dịch trong hệ sinh thái cộng đồng của *League of Legends*. Đây là project học tập, không liên kết với Riot Games.

Năm nhóm câu hỏi:

1. Phân tích meta tướng theo vị trí và phiên bản.
2. Gợi ý lên đồ theo tướng và trận đấu.
3. Tra khuyến mãi cửa hàng.
4. Tra skin đang mở bán, có thể lọc theo tướng.
5. Hỗ trợ giao dịch RP/skin bị lỗi hoặc vật phẩm chưa nhận.

Các tool và nguồn dữ liệu hiện có:

- `lookup_order(order_id)`: đọc `data/lookup_order.json`, trả trạng thái thanh toán và nhận vật phẩm.
- `authenticate_player(player_tag, demo_code)`: xác thực tài khoản demo tại `data/accounts.json`; không tích hợp với Riot và không nhận Riot password thật.
- `lookup_my_orders(authenticated_player_tag)` / `lookup_order(order_id, authenticated_player_tag)`: giới hạn kết quả đơn theo người đã đăng nhập. Người chơi có thể liệt kê đơn của mình để biết order ID.
- `lookup_available_skins(champion=None)`: đọc knowledge pack `shop/snapshot.json`; chỉ lọc theo tướng khi snapshot có trường champion đã xác minh.
- `search_helpdesk_knowledge(category, champion, role)`: đọc snapshot hiện hành trong `meta/`, `builds/`, `shop/` tại lúc gọi.

Knowledge packs hiện có: `meta/` (snapshot Lolalytics, coverage có giới hạn), `builds/` (snapshot Pros.lol, manifest coverage trong `builds/coverage.json`) và `shop/` (snapshot Rotations.lol, partial). Các tool chỉ đọc record phù hợp thay vì gửi nguyên snapshot lớn cho LLM; không suy diễn ngoài field đã thu thập.

Tài khoản demo và trạng thái RP/đơn nằm local trong `data/accounts.json`; file này có thể thay đổi khi chạy và không được commit. Đơn hàng seed ban đầu ở `data/lookup_order.json`. Mật khẩu tài khoản mới được hash; đăng ký/đăng nhập qua CLI, không gửi password vào prompt.

## Repo và trạng thái Git

- Repo local: `C:\Users\LONGHAI\Documents\ChatGPT\Agent`.
- GitHub: `https://github.com/longhai-mine/Lab1_AgenticAi-Build-HelpDesk-Agent-POC-`.
- Branch chuẩn để làm việc và review: `master`, upstream `origin/master`.
- Commit ban đầu: `ca59703 docs: define League helpdesk scope`.
- Trước khi làm task mới, kiểm tra trạng thái thật bằng Git; tài liệu này có thể cũ sau các task tiếp theo.

## Nguyên tắc dữ liệu meta

Meta là dữ liệu thay đổi theo patch, khu vực, rank, queue và thời điểm. Mọi phân tích phải ghi ngày/giờ truy cập, patch, khu vực, queue và rank bracket. Không khẳng định số liệu Lolalytics là khuyến nghị chính thức của Riot. Phân biệt win rate thô với win rate kỳ vọng của bracket, và tránh xếp hạng tướng chỉ theo win rate nếu mẫu nhỏ.
