# SHOP-001 — Knowledge pack khuyến mãi và skin đang mở bán

## Mục tiêu

Thiết kế và tạo dữ liệu để Helpdesk Agent trả lời hai câu hỏi:

1. Hiện có khuyến mãi nào trong cửa hàng?
2. Những skin nào đang được mở bán? Có thể lọc theo tướng không?

Nguồn dữ liệu chính là [Rotations.lol — Skin Sales](https://www.rotations.lol/sales). Đây là task độc lập, **không thuộc WB**. Không tự thêm hoặc sửa dòng trên `Worker_Builder/TASK_BOARD.md`; manager sẽ quyết định việc điều phối board sau khi các agent hiện tại hoàn tất.

## Yêu cầu phân tích nguồn

- Mở và kiểm tra trang trực tiếp tại thời điểm làm; ghi timestamp có timezone.
- Xác định trang hiển thị đầy đủ mục đang sale hay có phân trang/lọc/giới hạn. Nếu không thể kiểm chứng toàn bộ danh sách, nêu rõ giới hạn và không gọi snapshot là danh sách đầy đủ.
- Ghi nhận chính xác các trường được trang cung cấp, ví dụ tên item, loại (skin/chroma/bundle nếu có), tướng liên quan, giá gốc, giá sale, phần trăm giảm, thời gian kết thúc/còn lại, và URL chi tiết.
- Chỉ lấy dữ liệu hiển thị công khai trên website. Không gọi API nội bộ không được tài liệu hóa, không vượt qua kiểm soát truy cập, không đưa thông tin tài khoản/credential vào repo.
- Phân biệt sale tuần với Mythic Shop: trang nguồn nói Mythic Shop luân phiên riêng. Không đưa nội dung Mythic vào snapshot sale trừ khi nguồn sale thực sự liệt kê nó.
- Ghi chú rõ “skin đang mở bán” trong knowledge pack này nghĩa là những skin được nguồn liệt kê ở đợt sale hiện tại; không suy diễn thành toàn bộ skin người chơi có thể mua trong client.

## Cấu trúc đầu ra và allowlist

Chỉ tạo/cập nhật đúng ba file sau:

```text
shop/
├── README.md
├── analysis.md
└── snapshot.json
```

### `shop/README.md`

Viết như hướng dẫn cho một LLM hoặc developer mới đọc lần đầu, đủ để sử dụng dữ liệu ngay:

- Mục đích và hai loại câu hỏi được hỗ trợ.
- Nguồn, thời điểm snapshot, phạm vi và tần suất/điều kiện refresh đã xác minh.
- Định nghĩa từng trường và đơn vị (giá RP, giảm %, thời gian UTC/local nếu biết).
- Cách lọc theo tên skin hoặc tướng; xử lý tên tướng/skin không khớp và không có kết quả.
- Cách trả lời có kèm giá gốc, giá sale, mức giảm và thời hạn nếu có.
- Giới hạn: dữ liệu snapshot có thể cũ; Rotations.lol là nguồn bên thứ ba, không phải Riot; Mythic Shop tách riêng; không khẳng định toàn bộ catalog nếu chỉ có danh sách sale.
- Hướng dẫn luôn nêu ngày cập nhật và nhắc kiểm tra cửa hàng trong client trước khi mua.

### `shop/analysis.md`

- Tóm tắt nội dung, loại item và các trường mà trang thực sự công bố.
- Ghi phương pháp thu thập, thời điểm, tính đầy đủ/phần nào không xác minh được.
- Tóm tắt cách trả lời hai câu hỏi trên và các tình huống nên báo không đủ dữ liệu.
- Đặt liên kết nguồn gần dữ kiện/nhận định; không sao chép nội dung dài.

### `shop/snapshot.json`

JSON hợp lệ và máy đọc được. Dùng metadata tường minh và records; ví dụ schema khởi điểm (điều chỉnh nếu trang thực tế có trường khác):

```json
{
  "metadata": {
    "source": "Rotations.lol",
    "source_url": "https://www.rotations.lol/sales",
    "captured_at": "ISO-8601 timestamp with timezone",
    "sale_period": null,
    "coverage": "complete | partial | unknown",
    "currency": "RP",
    "notes": []
  },
  "items": [
    {
      "name": "Skin name",
      "item_type": "skin | chroma | bundle | other",
      "champion": "Champion name or null",
      "original_price_rp": null,
      "sale_price_rp": null,
      "discount_percent": null,
      "sale_ends_at": null,
      "source_url": "item detail URL or sales page URL"
    }
  ]
}
```

Không bịa giá, phần trăm, champion, thời hạn hoặc cỡ dữ liệu. Trường không được nguồn cung cấp phải là `null`; diễn giải field/unknown trong README. Nếu website chỉ cho biết countdown, không quy đổi thành timestamp chính xác nếu không thể xác minh timezone. Lưu đủ các mục có thể quan sát; nếu trích mẫu thay vì toàn bộ, khai báo `coverage: "partial"`, nêu cách chọn và không trả lời như danh sách trọn vẹn.

## Quy tắc Git và phối hợp

- Làm trực tiếp trên `master`, theo `Worker_Builder/WORKER_RULES.md`.
- Trước khi sửa, kiểm tra `git status --short`, branch hiện tại và đồng bộ `git pull --ff-only origin master`. Nếu working tree không sạch, branch không phải `master`, hoặc có thay đổi mới trong phạm vi `shop/`, dừng và báo manager; không stash/reset/ghi đè.
- Không chỉnh `meta/`, `builds/`, `Worker_Builder/TASK_BOARD.md` hoặc source code ứng dụng.
- Sau khi hoàn tất, kiểm tra JSON bằng parser, chạy `git diff --check`, review diff, stage đúng ba file allowlist, tạo một commit riêng và push `master`.
- Báo manager các file, timestamp, phạm vi coverage, kiểm tra, commit SHA và blocker.

## Điều kiện hoàn tất

- Có đủ ba file theo cấu trúc trên.
- README cho LLM biết rõ snapshot dùng được đến đâu và cách trả lời có lọc theo tướng.
- Mọi số liệu có nguồn; unknown để `null`; JSON parse hợp lệ.
- Không thay đổi board hoặc file ngoài allowlist.
