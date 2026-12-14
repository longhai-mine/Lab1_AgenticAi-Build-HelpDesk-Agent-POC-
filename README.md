# League of Legends Helpdesk Agent

## Doanh nghiệp giả lập

**Rift Support** là đội ngũ hỗ trợ người chơi của một doanh nghiệp giả lập cung cấp dịch vụ cộng đồng và hỗ trợ giao dịch cho *League of Legends*. Đây là dự án học tập; dữ liệu cửa hàng và giao dịch dùng trong các bước tiếp theo sẽ là dữ liệu JSON giả lập, không phản ánh thông tin trực tiếp từ Riot Games.

## Năm loại câu hỏi hỗ trợ

1. **Phân tích meta tướng:** Tướng nào đang hiệu quả theo vị trí và phiên bản?
2. **Gợi ý lên đồ:** Nên chọn trang bị nào cho tướng và trận đấu cụ thể?
3. **Khuyến mãi cửa hàng:** Hiện có ưu đãi nào trong cửa hàng?
4. **Skin có thể mua:** Những skin nào đang được mở bán, có thể lọc theo tướng?
5. **Sự cố giao dịch:** Đơn mua RP hoặc skin có trạng thái thế nào, và vật phẩm đã được nhận chưa?

## Hai tool tra cứu dự kiến

- **`lookup_order(order_id)`**: Đọc dữ liệu đơn hàng giả lập để tra sản phẩm, trạng thái thanh toán và trạng thái nhận vật phẩm. Dữ liệu đặt tại `data/lookup_order.json`.
- **`lookup_available_skins(champion=None)`**: Đọc danh sách skin giả lập đang mở bán, tùy chọn lọc theo tên tướng. Dữ liệu đặt tại `data/lookup_available_skins.json`.

Hai tool chỉ đọc dữ liệu. Danh sách skin được xem như “tồn kho” trong phạm vi bài tập, nghĩa là skin có đang được mở bán hay không, không phải lượng hàng vật lý.
