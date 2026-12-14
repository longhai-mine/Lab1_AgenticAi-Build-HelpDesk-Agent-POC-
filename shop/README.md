# Rift Support — snapshot khuyến mãi cửa hàng LoL

## Mục đích

Knowledge pack này hỗ trợ câu hỏi về ưu đãi đang được Rotations.lol liệt kê và skin nằm trong các đợt sale trên trang Skin Sales. Snapshot là dữ liệu đọc tại một thời điểm, không phải cửa hàng trực tiếp.

## Nguồn và phạm vi

- Nguồn: [Rotations.lol — Skin Sales](https://www.rotations.lol/sales), bên thứ ba, không được Riot Games chứng thực.
- Chụp lúc `2026-12-14T19:17:30+07:00` (Asia/Ho_Chi_Minh, UTC+7).
- Trang có 15 skin ở Weekly skin sale và 41 skin ở Limited time sales. Snapshot lưu toàn bộ 56 thẻ trong hai mục này. Phần Blue Essence Emporium hiển thị tổng 4.929 mục nhưng chỉ tải 100 lúc quan sát; phần này không nằm trong snapshot. Vì thế `coverage` là `partial` cho toàn trang.
- Trang bán hàng cho biết đợt tuần chạy một tuần và tự đổi khi đợt mới bắt đầu; FAQ ghi bắt đầu Thứ Hai 10:00 AM Pacific (tương ứng Thứ Ba 01:00 GMT+7 trong trang tại thời điểm chụp). Mục Limited time có lịch riêng. Thời hạn dưới đây là thời gian hiển thị trên trang quy đổi theo múi giờ Asia/Ho_Chi_Minh.
- Mythic Shop luân phiên riêng, giá bằng Mythic Essence; không gộp vào dữ liệu này.

## Trường dữ liệu

- `name`: tên đúng như thẻ nguồn.
- `item_type`: loại item; các mục trong snapshot đều là `skin`.
- `champion`: tên tướng nếu nguồn công bố riêng. Trang sale không đưa trường tướng riêng trên thẻ, vì vậy giá trị hiện là `null`; không suy diễn tướng từ tên skin.
- `original_price_rp`: giá gốc RP, chỉ có cho thẻ Weekly skin sale.
- `sale_price_rp`: giá sale RP, chỉ có cho thẻ Weekly skin sale.
- `displayed_price_rp`: giá RP duy nhất hiển thị ở thẻ Limited time. Nguồn không ghi đó là giá gốc hay giá sale, nên không diễn giải thành `sale_price_rp`.
- `discount_percent`: phần trăm giảm được thẻ công bố; `null` nếu thẻ không có mức giảm.
- `sale_ends_at`: thời hạn theo giờ địa phương nếu trang hiển thị; `null` nếu không có.
- `source_url`: liên kết chi tiết item được trang cung cấp.

Các số giá là RP như nhãn RP trên nguồn. `null` nghĩa là nguồn không công bố trường đó trong thẻ, không có nghĩa giá bằng 0.

## Cách tra cứu và trả lời

1. Lọc `items` theo tên skin không phân biệt hoa thường; có thể chuẩn hóa dấu câu/khoảng trắng và yêu cầu làm rõ nếu có nhiều kết quả.
2. Để lọc theo tướng, chỉ dùng `champion` khi giá trị có mặt. Trong snapshot hiện tại tất cả đều `null`, nên không thể xác nhận đầy đủ danh sách sale theo tướng. Hãy nói rõ giới hạn và đề nghị kiểm tra trang/client hoặc làm rõ tên skin.
3. Với Weekly skin sale, trả tên skin, giá gốc, giá sale, mức giảm và thời hạn. Với Limited time, chỉ trả mức giá đang hiển thị và thời hạn; không tự tính phần trăm giảm khi thiếu giá gốc.
4. Nếu không khớp tên, nói rằng snapshot không có kết quả và gợi ý kiểm tra cách viết/tên skin. Không khẳng định item không bán trong client.
5. Luôn nêu ngày snapshot; nhắc người chơi kiểm tra cửa hàng trong client trước khi mua vì giá và đợt sale có thể đã đổi.

## Giới hạn và làm mới

Snapshot là bản ghi từng thời điểm của Rotations.lol; dữ liệu có thể cũ ngay sau khi đợt sale đổi. Không đại diện cho toàn bộ catalog skin có thể mua, các mục Blue Essence, Mythic Shop, hoặc trạng thái cửa hàng theo khu vực/tài khoản. Khi refresh, đọc lại trang công khai, ghi timestamp và múi giờ, xác minh số lượng từng mục và thẻ đang tải, không gọi API nội bộ, rồi cập nhật cả ba file. Chỉ gọi snapshot đầy đủ nếu mọi mục trong phạm vi đã được quan sát; nếu mục nào bị phân trang/lazy-load hoặc loại khỏi phạm vi, giữ `coverage: partial` và ghi chú.
