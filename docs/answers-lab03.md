# Câu hỏi thảo luận – Lab 03

## 1. Merge base là gì?
- **Merge base** là commit tổ tiên chung gần nhất của hai nhánh trước khi chúng phân nhánh ra làm hai hướng phát triển khác nhau (có thể tra cứu bằng `git merge-base <branchA> <branchB>`).
- Khi thực hiện 3-way merge, Git so sánh cả hai nhánh với **merge base** để biết nhánh nào đã thay đổi dòng nào; nếu cả hai nhánh cùng sửa một đoạn so với merge base thì mới phát sinh xung đột (merge conflict).

## 2. Vì sao trên nhánh `master` và `release/*` bắt buộc phải dùng `git revert` thay vì `git reset`?
- `git reset` dời con trỏ nhánh lùi lại và **viết lại lịch sử**, nếu dùng trên nhánh chung (`master`, `release/*`) sẽ đòi hỏi `git push --force`, gây phân kỳ lịch sử cho toàn đội, làm mất dấu vết kiểm toán và vi phạm branch protection.
- `git revert` giữ nguyên toàn bộ lịch sử cũ và **tạo một commit mới đảo ngược thay đổi**, đi qua quy trình Pull Request bình thường nên hoàn toàn an toàn cho nhánh chung và bảo toàn khả năng truy vết (audit trail) của SCM.
