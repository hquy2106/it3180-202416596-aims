# Câu hỏi thảo luận – Lab 04

## 1. Vì sao nhánh `release/*` không bao giờ merge ngược vào `master`?
- Nhánh `release/*` chứa các thay đổi đặc thù riêng của dòng phiên bản đã phát hành (như nâng số phiên bản PATCH `1.0.1`, mục changelog riêng cho bản đó hoặc bản vá tương thích ngược chỉ dùng cho dòng cũ).
- Nếu merge ngược `release/*` vào `master` sẽ dễ gây xung đột số phiên bản (`1.0.1` đè lên `1.1.0` trên `master`) và làm lịch sử phát triển chính bị rối. Thay vào đó, mọi bản sửa lỗi trên `release/*` chỉ được đưa về `master` có chọn lọc bằng `git cherry-pick -x` thông qua Pull Request.

## 2. So sánh Release Flow với GitFlow
- **Số nhánh sống lâu dài:** Release Flow chỉ có **1 nhánh chính (`master`)** sống lâu dài và các nhánh `release/*` cắt ra theo từng đợt phát hành; GitFlow duy trì **2 nhánh chính song song (`main` và `develop`)** cùng các nhánh trung gian `release/*`, `hotfix/*`.
- **Độ phức tạp & tốc độ tích hợp:** Release Flow đơn giản hơn, nhánh tính năng sống ngắn nên tránh được "merge hell" và không cần merge ngược nhánh release về `develop` + `main` như GitFlow. GitFlow phù hợp hơn cho sản phẩm phát hành theo chu kỳ dài với nhiều môi trường (dev/staging/prod) tách biệt.

## 3. Vì sao ở Lab 04 tăng số phiên bản lên `1.0.0` mà không phải `0.4.0`?
- Theo **Semantic Versioning (SemVer)**, chuỗi `0.y.z` (`v0.1.0` – `v0.3.0` ở Lab 01–03) dùng cho giai đoạn phát triển ban đầu khi API và cấu trúc chưa ổn định.
- Tại Lab 04, sản phẩm `AIMS-mini` đã hoàn thiện đầy đủ các chức năng cốt lõi (quản lý giỏ hàng, in chi tiết, tìm kiếm, giảm giá, kiểm thử đơn vị) và sẵn sàng đóng gói phát hành chính thức cho người dùng, nên đánh dấu cột mốc ổn định đầu tiên là **`1.0.0`** (MAJOR = 1).
