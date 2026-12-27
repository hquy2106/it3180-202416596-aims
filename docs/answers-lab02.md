# Câu hỏi thảo luận – Lab 02

## 1. Vì sao phải đồng bộ nhánh làm việc với `master` trước khi gửi Pull Request?
- Trong khi phát triển một nhánh tính năng, `master` có thể đã tiếp nhận các PR khác từ đồng đội.
- Đồng bộ `origin/master` vào nhánh của mình trước giúp phát hiện và giải quyết xung đột (merge conflict) ngay trên máy cục bộ, đồng thời kiểm thử tích hợp (`python main.py`, unit test) trên trạng thái mã mới nhất trước khi yêu cầu reviewer duyệt PR.

## 2. Khi nào không được dùng `git rebase`?
- **Không được rebase các commit/nhánh đã chia sẻ (đã push cho người khác kéo về dùng chung)** như `master`, `release/*`, hoặc nhánh tính năng có nhiều người cùng commit.
- Vì `rebase` tạo ra các commit mới với mã SHA hoàn toàn khác (viết lại lịch sử), làm phân kỳ lịch sử của những người khác và dễ gây mất commit hoặc xung đột lặp lại khi push/pull.

## 3. Nhánh `feature/*` khác nhánh `topic/*` ra sao?
- `feature/*` dành riêng cho việc phát triển **tính năng mới của phần mềm** (mã nguồn nghiệp vụ hướng tới người dùng, ví dụ `feature/cart-print`, `feature/search-by-title`).
- `topic/*` dành cho các **chủ đề, công việc hỗ trợ không phải tính năng sản phẩm** như tài liệu, thiết kế, mẫu PR, cấu hình CI hay chuẩn bị phát hành (ví dụ `topic/pr-template`, `topic/use-case-diagram`, `topic/prepare-release-1.0.0`).
