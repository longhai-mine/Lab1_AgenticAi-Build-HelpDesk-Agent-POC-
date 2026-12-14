# WB-001 — Phân tích meta game hiện tại và tạo knowledge pack

## Mục tiêu

Phân tích meta *League of Legends* hiện tại bằng dữ liệu công khai trên [Lolalytics](https://lolalytics.com/) và tạo một thư mục `meta/` mà LLM tương lai có thể đọc để hiểu phạm vi, nguồn, giới hạn rồi sử dụng dữ liệu ngay. Đây là nghiên cứu dữ liệu cho sản phẩm; không xây scraper/API và không sửa code ứng dụng trong task này.

## Nguồn và phạm vi

- Nguồn chính: trang chủ và tier list của Lolalytics; ưu tiên trang thống kê theo từng role.
- Ghi rõ ngày/giờ truy cập, patch đang chọn, region, queue, rank bracket và cỡ mẫu nếu trang hiển thị.
- Phạm vi mặc định: Ranked Solo/Duo, Global, Emerald+, patch live mới nhất trên trang. Nếu các filter không còn đúng, ghi rõ filter thực tế và lý do.
- Dùng win rate, pick rate, ban rate, games/sample size và tier/rank context khi có. Nêu rằng win rate trung bình của bracket có thể khác 50% theo cách Lolalytics tính; so sánh trong cùng filter.
- Chọn đại diện theo từng vị trí (top, jungle, mid, bot, support), nêu nhóm mạnh/đáng chú ý và ít nhất một trường hợp cần thận trọng do mẫu nhỏ hoặc pick/ban cao. Không khẳng định nhân quả từ thống kê mô tả.
- Thêm liên kết trực tiếp tới trang/filter hỗ trợ kết luận; ghi nguồn gần từng bảng/nhận định. Không sao chép bài viết dài.

## Cấu trúc đầu ra bắt buộc

- Chỉ tạo/cập nhật các file sau (allowlist):
  - `meta/README.md`
  - `meta/analysis.md`
  - `meta/snapshot.json`
- `meta/README.md` là entry point bắt buộc cho LLM. Ghi rõ mục đích, ngày cập nhật, filter và patch, định nghĩa metric/field, cách đọc `snapshot.json`, cách trích nguồn khi trả lời, giới hạn và quy trình refresh khi patch/filter đổi. Nêu rõ đây là snapshot thống kê, không phải lời khuyên đảm bảo thắng hay dữ liệu chính thức Riot.
- `meta/analysis.md` gồm tóm tắt điều hành; phương pháp/filter; bảng cho cả 5 vị trí (top, jungle, mid, bot, support); nhóm tướng đáng chú ý; ít nhất một cảnh báo về pick/ban hoặc độ phổ biến thấp; cách áp dụng vào câu trả lời agent; giới hạn và nguồn đặt cạnh nhận định.
- `meta/snapshot.json` chứa cùng dữ liệu cốt lõi ở dạng JSON hợp lệ để code/LLM đọc máy. Đề xuất schema tối thiểu:
  ```json
  {
    "metadata": {
      "source": "Lolalytics",
      "captured_at": "ISO-8601 timestamp with timezone",
      "patch": "string",
      "region": "Global",
      "queue": "Ranked Solo/Duo",
      "rank_bracket": "Emerald+",
      "source_url": "https://lolalytics.com/lol/tierlist/"
    },
    "champions": [
      {
        "name": "Fiora",
        "role": "top",
        "tier": "S+",
        "win_rate_percent": 52.51,
        "pick_rate_percent": 4.59,
        "ban_rate_percent": 6.49,
        "lane_rate_percent": 96.64,
        "sample_size": null,
        "source_url": "role-specific Lolalytics URL"
      }
    ]
  }
  ```
- Fill `sample_size` only when the source exposes a verifiable champion/role sample count; otherwise use `null`, never estimate. Omit a metric only if unavailable and document that in README. Keep numeric rates as percentages (e.g. `52.51`, not `0.5251`). Ensure JSON parses and avoid prose-only claims that contradict the structured snapshot.
- Dùng dữ liệu được quan sát thực tế tại lúc làm; không coi snapshot dưới đây là dữ liệu hiện hành nếu website đã đổi.

## Snapshot tham khảo khi brief được tạo

Trang chủ Lolalytics hiển thị patch **16.24**, Ranked Solo/Duo, Global, Emerald+; hiển thị average Emerald+ win rate **51.57%** và **10,242,317** champion observations cho patch 16.24. Đây chỉ là snapshot tham khảo lúc 2026-12-14; worker cần kiểm tra lại khi thực hiện.

## Hoàn tất

- README đủ để một LLM hiểu và sử dụng snapshot không cần hỏi lại định nghĩa/filter.
- JSON parse hợp lệ; mọi số liệu trong báo cáo gắn filter và nguồn.
- Không sửa file ngoài allowlist.
- Chạy `git diff --check`, review diff, tạo một commit riêng, push `master` và báo SHA cho manager.
