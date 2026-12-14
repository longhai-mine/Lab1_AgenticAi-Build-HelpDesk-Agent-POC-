# Phân tích nguồn Skin Sales

## Tóm tắt

Tại thời điểm chụp, trang Rotations.lol liệt kê 15 skin trong Weekly skin sale và 41 skin trong Limited time sales. Thẻ tuần công bố giá RP gốc, giá sau giảm và phần trăm giảm. Thẻ giới hạn thời gian trong lượt quan sát này chỉ công bố tên, skinline và một giá RP; không có giá gốc hay mức giảm để kiểm chứng. Snapshot lưu đủ 56 thẻ skin đó.

Trang cũng có Blue Essence Emporium: bộ đếm báo 4.929 mục, nút tải thêm cho biết 4.829 mục còn lại sau 100 thẻ đầu. Mục này không được thu thập vào snapshot RP nên độ bao phủ toàn trang là `partial`. Không thấy mục chroma sale hoặc other items đang có thẻ trong DOM lúc chụp. Trang xác nhận Mythic Shop tách riêng và dùng Mythic Essence.

## Phương pháp và thời điểm

Đọc trang [Skin Sales](https://www.rotations.lol/sales) trực tiếp ngày 14-12-2026 lúc 19:17:30, múi giờ Asia/Ho_Chi_Minh (UTC+7). Kiểm tra bộ đếm mục và các thẻ công khai trên trang; không đăng nhập, không gọi API không tài liệu hóa. Thời hạn Weekly hiển thị 15-12-2026 01:00; Limited time hiển thị 08-01-2027 02:00 theo giờ địa phương. Trang nói sale tuần đổi tự động mỗi tuần; FAQ nêu lịch 10:00 AM Pacific vào Thứ Hai, tương ứng Thứ Ba 01:00 ở UTC+7.

Phạm vi hoàn chỉnh cho hai nhóm skin sale có thể quan sát (15 + 41); không đầy đủ cho toàn trang vì Blue Essence Emporium chưa được tải hết và bị loại khỏi snapshot. Mỗi `source_url` trỏ đến trang chi tiết item được liên kết ngay trên thẻ sale. Tướng không được nêu riêng trên thẻ, nên `champion` để `null`.

## Cách áp dụng trong câu trả lời agent

- Hỏi khuyến mãi: tìm trong Weekly và Limited time; phân biệt rõ giá sale được công bố với giá duy nhất đang hiển thị.
- Hỏi skin đang sale theo tên tướng: snapshot hiện không có dữ liệu tướng có thể xác nhận. Không suy ra từ tên skin; nêu giới hạn và mời người chơi cung cấp tên skin cụ thể hoặc kiểm tra cửa hàng trong client.
- Tên không khớp: nói không tìm thấy trong snapshot ngày 14-12-2026; không khẳng định không thể mua ở nơi khác.
- Mọi câu trả lời cần nêu ngày cập nhật, lưu ý trang bên thứ ba và nhắc xác nhận giá/thời hạn trong client trước khi mua.

## Nguồn

- [Skin Sales — danh sách, bộ đếm, giá và thời hạn](https://www.rotations.lol/sales)
- [Mythic Shop — mục luân phiên riêng](https://www.rotations.lol/mythic)

Rotations.lol ghi rõ trang không được Riot Games chứng thực. Dữ liệu mô tả những gì trang liệt kê tại lúc đọc, không đảm bảo ưu đãi hoặc giá trong client của người chơi.
