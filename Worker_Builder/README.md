# Worker Builder

Đây là thư mục điều phối công việc Codex cho project **League of Legends Helpdesk Agent**. Manager duy trì backlog và giao các task cụ thể; worker Codex thực hiện đúng task được giao, tạo commit riêng trên `master`, rồi cập nhật trạng thái để manager review.

## Quy trình

1. Manager đọc `PROJECT_SUMMARY.md`, `TASK_BOARD.md` và hướng dẫn trong `WORKER_RULES.md` trước khi giao việc.
2. Mỗi task chỉ định rõ mục tiêu, phạm vi file được sửa, đầu ra, điều kiện hoàn tất và commit mong muốn. Không giao task mới chạm cùng file khi task trước còn `IN_PROGRESS`.
3. Worker làm trực tiếp trên branch `master`. Trước khi sửa, kiểm tra `git status`, `git branch --show-current` và `git pull --ff-only origin master`. Nếu branch khác `master`, có thay đổi không thuộc task, hoặc pull thất bại thì dừng và báo manager.
4. Worker chỉ sửa các file trong allowlist của task. Sau khi hoàn tất, worker kiểm tra diff, chạy xác minh được yêu cầu, tạo đúng một commit cho task và push `master`.
5. Worker gửi commit SHA, các file đã sửa, xác minh và blockers. Manager review kết quả, sau đó cập nhật `TASK_BOARD.md` và phân công task tiếp theo.

## Trạng thái hiện tại

- Tóm tắt dự án và yêu cầu đã thống nhất: `PROJECT_SUMMARY.md`.
- Backlog, phân công và kiểm soát trùng lặp: `TASK_BOARD.md`.
- Quy tắc worker đầy đủ: `WORKER_RULES.md`.
- Task đầu tiên: `tasks/ANALYSIS_GAME.md`.
- Kết quả task đầu dự kiến: `results/meta_analysis.md`.
- Task cửa hàng độc lập, không thuộc WB: `tasks/SHOP_SALES.md` (chưa giao/chưa bắt đầu).
- Task làm lại knowledge pack build trên toàn bộ champion/vị trí khả dụng: `tasks/PRO_BUILDS.md` (đã thiết kế lại; chưa giao).

Mọi task có trạng thái `IN_PROGRESS` phải được đăng ký trên board trước khi bắt đầu. Sau khi review, manager đổi trạng thái thành `DONE` hoặc `BLOCKED`; không xóa lịch sử task.
