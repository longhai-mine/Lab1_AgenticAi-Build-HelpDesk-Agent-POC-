# Task board

Manager là người duy nhất sửa board. Trạng thái: `READY`, `IN_PROGRESS`, `REVIEW`, `DONE`, `BLOCKED`.

| ID | Task | Status | Owner | File reservation | Depends on |
|---|---|---|---|---|---|
| WB-001 | Phân tích meta game hiện tại từ Lolalytics và tạo knowledge pack | IN_PROGRESS | analytic | `meta/README.md`, `meta/analysis.md`, `meta/snapshot.json` | Không |
| WB-002 | Thiết kế schema Pydantic cho ý định helpdesk | READY | Chưa giao | Chưa phân công | WB-001 (định nghĩa use case) |
| WB-003 | Tạo JSON mẫu và hai tool tra đơn hàng/skin đang bán | READY | Chưa giao | Chưa phân công | WB-002 |
| WB-004 | Dựng agent loop có ngân sách bước và phát hiện lặp | READY | Chưa giao | Chưa phân công | WB-002, WB-003 |
| WB-005 | Chạy ba câu hỏi mẫu, lưu output và hoàn thiện hướng dẫn | READY | Chưa giao | Chưa phân công | WB-004 |

## Quy tắc phân công chống xung đột

- Chỉ một task được `IN_PROGRESS` tại một thời điểm cho đến khi có quy trình kiểm soát đồng thời an toàn trên `master`.
- Manager điền Owner và File reservation trước khi giao. Nếu hai task cần cùng file, phải tuần tự hóa hoặc chia lại allowlist; không giao đồng thời.
- Sau khi worker push, manager review `master`, rồi chuyển task sang `DONE`/`BLOCKED` trước khi giao task tiếp theo.
- Task `READY` chưa được phép sửa file.
