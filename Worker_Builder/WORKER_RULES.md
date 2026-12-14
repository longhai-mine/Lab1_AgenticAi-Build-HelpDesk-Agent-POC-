# Worker rules

## Git và branch

- Tất cả worker làm trực tiếp trên `master`; không tạo branch, worktree hay PR cho task được giao.
- Trước khi sửa: xác nhận `git branch --show-current` là `master`, `git status --short` sạch, rồi đồng bộ `git pull --ff-only origin master`.
- Nếu có thay đổi chưa commit, branch sai, conflict, hoặc người khác đang có task `IN_PROGRESS`, dừng trước khi sửa và báo manager. Không stash, reset, checkout hoặc ghi đè thay đổi của người khác.
- Chỉ stage các file thuộc allowlist task. Không dùng `git add -A`.
- Mỗi task là một commit riêng. Sau khi commit, push `master` (`git push origin master`) và báo SHA.
- Nếu push bị từ chối vì remote tiến lên, không force-push. Báo manager để tuần tự hóa/review trạng thái mới.

## Phạm vi và phối hợp

- Chỉ sửa file được liệt kê trong task. Nếu cần file/phạm vi khác, đề xuất với manager, không tự mở rộng.
- Đọc `TASK_BOARD.md` trước khi bắt đầu. Không nhận task có file trùng task đang `IN_PROGRESS`.
- Không chỉnh task của worker khác. Ghi kết quả vào file output đã chỉ định và trả tóm tắt ngắn: thay đổi, kiểm tra, commit SHA, push status, blocker.
- Không đưa credential/token vào repo, log hoặc output.

## Hoàn tất

- Review `git diff --check` và `git diff` trước commit.
- Chỉ chạy các kiểm tra phù hợp với task; không tuyên bố đã kiểm tra nếu chưa chạy.
- Cập nhật trạng thái task qua manager; manager là người duy nhất sửa `TASK_BOARD.md`.
