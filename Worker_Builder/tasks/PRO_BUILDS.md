# BUILD-001 — Làm lại Pros.lol build knowledge pack với coverage toàn game

## Vì sao phải làm lại

`builds/snapshot.json` hiện chỉ có **hai ví dụ: Ahri mid và Fiora top**. Đây không đáp ứng câu hỏi sản phẩm “Tìm lối lên đồ hợp lí cho từng trận đấu”, vì agent không có dữ liệu tham khảo cho phần lớn champion và vị trí. Không được coi thêm một vài ví dụ là hoàn tất task.

## Mục tiêu

Tạo bộ dữ liệu Pros.lol có coverage rõ ràng cho **toàn bộ champion trong champion index và mọi role có build page/dữ liệu khả dụng**, để agent có thể tìm được quan sát build phù hợp theo champion + role. Dữ liệu pro là một nguồn tham khảo về lựa chọn phổ biến, không tự nó quyết định build tối ưu cho matchup người dùng.

Nguồn chính: [Pros.lol Champions](https://pros.lol/champions/) và các trang `/champion/{slug}/probuilds/` tương ứng. Dùng filter role/league khi trang cung cấp. Không dùng một vài champion làm đại diện cho toàn bộ roster.

## Cấu trúc đầu ra bắt buộc

Worker được phép sửa các file dưới đây và chỉ các file dưới đây:

```text
builds/
├── README.md
├── analysis.md
├── coverage.json
└── snapshot.json
```

### 1. `builds/coverage.json` — chứng minh độ bao phủ

- Lấy danh mục champion từ index lúc thu thập, ghi `captured_at`, URL nguồn, tổng champion phát hiện được.
- Có một entry cho **mỗi champion trong index**, không chỉ champion có dữ liệu dễ lấy.
- Với từng champion, ghi role được hiển thị/có page data, tình trạng thu thập theo role (`collected`, `no_data`, `not_accessible`, `not_checked`), và URL đã kiểm tra.
- Tính/tổng hợp số champion index, champion đã kiểm tra, champion có dữ liệu, tổng cặp champion-role có dữ liệu, cặp chưa kiểm tra và cặp không có dữ liệu.
- Hoàn tất chỉ khi không còn `not_checked`. Nếu nguồn không cho phép kiểm tra hết, ghi coverage thực tế, nguyên nhân cụ thể và đánh dấu rõ là partial; không tuyên bố full coverage.

### 2. `builds/snapshot.json` — observations đọc được bằng máy

Ghi metadata về nguồn, timestamp có timezone, mô tả population, patch/window/sample-size fields (unknown là `null`), và danh sách records theo champion + role. Mỗi record gồm tối thiểu:

- champion canonical name và source slug;
- role;
- role share hoặc filter context nếu nguồn hiển thị;
- rune/keystone và item aggregate/frequency khi thực sự hiển thị;
- các trận build riêng biệt hiển thị trên page, kèm URL, người chơi/league/result nếu công khai, rune, danh sách item đúng thứ tự được render, và cờ `purchase_order_verified`;
- `data_status`, `sample_size`, `patch`, `collection_window` và các metric không được xác minh phải là `null` hoặc trạng thái thích hợp, không suy đoán.

Coverage phải ưu tiên dữ liệu tổng hợp theo page cho từng champion-role. Với mỗi champion-role có builds khả dụng, thu thập **ít nhất 5 build trận riêng biệt nếu trang hiển thị đủ**; nếu trang hiển thị ít hơn thì lấy tất cả, ghi số thực có và đánh dấu giới hạn. Không lặp cùng trận để đạt số lượng. Không tự dựng item order từ inventory cuối trận.

Mọi dữ liệu có thể lọc theo `champion` và `role`; không gom tất cả role vào một build chung. Nếu page hỗ trợ filter region/league/role, ghi filter đã dùng. Mỗi observation phải có source URL trực tiếp.

### 3. `builds/README.md` — hợp đồng sử dụng cho LLM

README phải giúp LLM mới dùng dữ liệu không cần hỏi người tạo:

- Đọc `coverage.json` trước, rồi tra `snapshot.json` theo champion + role.
- Định nghĩa schema, trường phần trăm, null, statuses và cách dùng link nguồn.
- Phân biệt aggregate frequency (mức độ xuất hiện trên trang) với item order trong một game cụ thể.
- Quy định trả lời: xác nhận champion/role; hỏi lane matchup, đối thủ/đội hình, rank/comfort; với trận đang chơi hỏi phút, vàng, đồ hiện có, đang dẫn/thua và nhu cầu giao tranh/objective.
- Chỉ nêu “thường gặp trong dữ liệu nguồn” khi tần suất support điều đó; nêu situational option khi có bằng chứng cụ thể. Tách rõ dữ kiện Pros.lol với suy luận gameplay của agent.
- Khi không có record champion-role hoặc coverage thiếu, phải nói rõ dữ liệu pack không bao phủ và hỏi thêm/đề xuất kiểm tra nguồn mới; không lấy build champion khác thay thế.
- Không hứa build đảm bảo thắng, không khẳng định đây là build tốt nhất ở patch/rank/matchup bất kỳ.
- Nêu freshness: mọi số liệu là snapshot và cần cập nhật lại khi patch hoặc trang thay đổi.

### 4. `builds/analysis.md` — phân tích và kiểm soát chất lượng

- Tóm tắt nguồn, phương pháp, thời điểm, filter và coverage thực tế.
- Tóm tắt xu hướng chỉ từ dữ liệu đã thu thập, phân biệt theo role; không suy rộng từ vài trận.
- Nêu giới hạn population, patch/window/sample size và cách render của trang.
- Có bảng coverage champion/role (hoặc summary machine-readable trỏ tới coverage.json), nêu rõ những lỗ hổng.
- Đưa ví dụ cách agent chuyển dữ liệu thành gợi ý trận cụ thể nhưng không biến quan sát pro thành kết luận nhân quả.

## Quy tắc thu thập và kiểm tra

- Quan sát các trang công khai trực tiếp; tôn trọng rate limit và website controls. Không gọi API private/undocumented, không vượt xác thực.
- Không đưa personal/secret data vào snapshot. Chỉ giữ tên hiển thị công khai cần thiết cho citation; có thể bỏ tên người chơi nếu không phục vụ mục đích.
- Kiểm tra toàn bộ JSON bằng parser. Viết/đưa ra một báo cáo coverage đối chiếu champion index với records để chứng minh không bỏ sót index item.
- Chạy `git diff --check`, review diff và đảm bảo dataset không chứa claims/fields bịa.

## Git, phạm vi và bàn giao

- Đây là task độc lập, **không phải WB**. Không sửa `Worker_Builder/TASK_BOARD.md` và không tự phân phối task khác.
- Đọc `Worker_Builder/WORKER_RULES.md`, làm trên `master`, xác nhận working tree sạch và pull ff-only trước khi sửa.
- Chỉ sửa bốn file trong allowlist `builds/` ở trên. Không sửa `meta/`, `shop/`, project source hoặc task brief.
- Vì dữ liệu hiện tại chỉ là hai ví dụ, hãy thay thế/cập nhật snapshot cũ để thành bộ coverage mới, không giữ tài liệu mô tả rằng pack chỉ cover Ahri/Fiora.
- Tạo một commit riêng và push `master`. Nếu có task khác đang sửa `builds/`, branch không sạch, hoặc remote tiến lên trong lúc làm, dừng và báo manager; không force push.
- Khi bàn giao, báo champion count nguồn, count champion-role collected/no-data/not-accessible, số build observations, thời điểm snapshot, kết quả validation, commit SHA và giới hạn còn lại.

## Điều kiện nghiệm thu

- Không chỉ một hoặc hai champion: coverage manifest có entry cho từng champion index và không còn status `not_checked` (hoặc task phải báo blocked với evidence rõ ràng nếu nguồn không cho phép).
- Bao phủ mọi role khả dụng; mỗi champion-role có trang build đều có aggregate observations và các game examples theo quy tắc trên.
- LLM có thể tra exact champion-role và biết khi nào không nên đưa khuyến nghị do thiếu dữ liệu.
- JSON hợp lệ, README mô tả đúng snapshot, analysis không khái quát quá dữ liệu.
