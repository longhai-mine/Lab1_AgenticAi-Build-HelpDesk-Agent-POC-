# WB-001 — Phân tích meta game hiện tại

## Mục tiêu

Phân tích meta *League of Legends* hiện tại bằng dữ liệu công khai trên [Lolalytics](https://lolalytics.com/) và viết báo cáo tiếng Việt để dùng làm đầu vào cho Helpdesk Agent. Đây là nghiên cứu dữ liệu cho sản phẩm; không xây scraper/API và không sửa code ứng dụng trong task này.

## Nguồn và phạm vi

- Nguồn chính: trang chủ và tier list của Lolalytics; ưu tiên trang thống kê theo từng role.
- Ghi rõ ngày/giờ truy cập, patch đang chọn, region, queue, rank bracket và cỡ mẫu nếu trang hiển thị.
- Phạm vi mặc định: Ranked Solo/Duo, Global, Emerald+, patch live mới nhất trên trang. Nếu các filter không còn đúng, ghi rõ filter thực tế và lý do.
- Dùng win rate, pick rate, ban rate, games/sample size và tier/rank context khi có. Nêu rằng win rate trung bình của bracket có thể khác 50% theo cách Lolalytics tính; so sánh trong cùng filter.
- Chọn đại diện theo từng vị trí (top, jungle, mid, bot, support), nêu nhóm mạnh/đáng chú ý và ít nhất một trường hợp cần thận trọng do mẫu nhỏ hoặc pick/ban cao. Không khẳng định nhân quả từ thống kê mô tả.
- Thêm liên kết trực tiếp tới trang/filter hỗ trợ kết luận; ghi nguồn gần từng bảng/nhận định. Không sao chép bài viết dài.

## Đầu ra và allowlist

- Chỉ tạo/cập nhật: `Worker_Builder/results/meta_analysis.md`.
- Báo cáo phải gồm: tóm tắt điều hành, phương pháp/filter, bảng 5 vị trí, giải thích cách đọc chỉ số và giới hạn, gợi ý cách agent nên trả lời câu hỏi meta, nguồn và thời điểm snapshot.
- Dùng dữ liệu được quan sát thực tế tại lúc làm; không coi snapshot dưới đây là dữ liệu hiện hành nếu website đã đổi.

## Snapshot tham khảo khi brief được tạo

Trang chủ Lolalytics hiển thị patch **16.24**, Ranked Solo/Duo, Global, Emerald+; hiển thị average Emerald+ win rate **51.57%** và **10,242,317** champion observations cho patch 16.24. Đây chỉ là snapshot tham khảo lúc 2026-12-14; worker cần kiểm tra lại khi thực hiện.

## Hoàn tất

- Báo cáo có thể đọc độc lập, tất cả số liệu gắn filter và nguồn.
- Không sửa file ngoài allowlist.
- Chạy `git diff --check`, review diff, tạo một commit riêng, push `master` và báo SHA cho manager.
