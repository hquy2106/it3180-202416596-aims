# Câu hỏi thảo luận – Lab 01

## 1. Vì sao nên dùng `git mv` thay vì di chuyển tệp thủ công?
- `git mv <nguồn> <đích>` thực hiện đồng thời việc đổi tên/di chuyển tệp trên ổ đĩa và đưa ngay thao tác xóa cũ + thêm mới vào Staging Area.
- Git dễ dàng nhận diện đây là thao tác **rename** (đổi tên/di chuyển) thay vì xóa tệp cũ và tạo tệp mới tách biệt, nhờ đó giữ nguyên lịch sử thay đổi của tệp khi tra cứu bằng `git log --follow -- aims/cart.py` và hiển thị rõ ràng dạng *renamed* trên tab *Files changed* của Pull Request.

## 2. Nhánh `release/lab01` có phải là một baseline không?
- **Có.** Trong Quản lý cấu hình phần mềm (SCM), *baseline* là một phiên bản đã được thống nhất, đóng băng tại một mốc cụ thể (ở đây là bài nộp Lab 01) để làm điểm tham chiếu và chỉ thay đổi thông qua quy trình kiểm soát thay đổi (như nhánh `hotfix/*` qua Pull Request).
- Nhánh `release/lab01` đánh dấu trạng thái hoàn chỉnh của sản phẩm cuối Lab 01, tách biệt với quá trình tiếp tục phát triển trên `master`.

## 3. Vì sao không commit thẳng lên `master` dù làm việc một mình?
- Giữ cho `master` luôn ở trạng thái ổn định, có thể chạy và kiểm thử được bất cứ lúc nào.
- Tạo thói quen kiểm soát thay đổi có kỷ luật: mỗi thay đổi được cô lập trên một nhánh có tên rõ mục đích (`refactor/*`, `feature/*`, `bugfix/*`), có bước tự review lại toàn bộ diff trên Pull Request trước khi tích hợp, giảm rủi ro đưa lỗi vào nhánh chính và thuận tiện hoàn tác hoặc mở rộng làm việc nhóm sau này.
