# Câu hỏi thảo luận – Lab 05

## 1. Ưu, nhược điểm của chiến lược *upstream first* so với *release first*?
- **Upstream first** (sửa lỗi trên `master` trước rồi `cherry-pick` sang các nhánh `release/*`, như Release Flow của Microsoft):
  - *Ưu điểm:* đảm bảo lỗi không bao giờ bị quên sửa trên `master` (tránh lỗi tái xuất hiện ở phiên bản tương lai); phù hợp với hệ thống lớn có CI/CD chạy mạnh trên `master`.
  - *Nhược điểm:* khi `master` đã tái cấu trúc hoặc thay đổi cấu trúc mã nhiều so với bản cũ, commit sửa trên `master` có thể khó `cherry-pick` ngược về `release/*` cũ và phát sinh nhiều xung đột; thời gian ra bản vá khẩn cho bản đang chạy có thể chậm hơn.
- **Release first** (tạo `hotfix/*` từ đúng nhánh `release/*` bị lỗi, vá & phát hành PATCH trước rồi `cherry-pick -x` sang `master` và các nhánh release khác, như mô hình của học phần):
  - *Ưu điểm:* vá đúng ngay phiên bản đang vận hành nhanh nhất và an toàn nhất (chỉ đổi đúng phần tối thiểu), không kéo theo tính năng chưa phát hành trên `master`.
  - *Nhược điểm:* nếu lập trình viên quên lan truyền (`cherry-pick`) bản vá về `master` hoặc sang các nhánh `release/*` khác thì lỗi sẽ bị sót lại ở các phiên bản sau.

## 2. Nếu quên lan truyền bản sửa sang `release/lab05`, lệnh nào ở Phần F sẽ phát hiện?
- Có thể phát hiện ngay bằng các lệnh kiểm toán ở Phần F:
  1. `git log --all --oneline --grep "cherry picked from commit <FIX_SHA>"` — sẽ chỉ thấy **1 bản cherry-pick** (trên `master`) thay vì **2 bản** (thiếu bản trên `release/lab05`).
  2. `git cherry -v origin/release/lab05 origin/release/lab04` — sẽ in dấu **`+`** trước commit sửa lỗi `fix: make search_by_title case-insensitive` (báo hiệu `release/lab05` chưa có bản vá tương đương).
  3. **Vòng lặp kiểm tra hành vi trên cả 3 dòng phiên bản** (`v1.0.1`, `v1.1.0`, `master`) — tại `v1.1.0` (hoặc `release/lab05`) sẽ in ra **`0`** thay vì **`1`**.
