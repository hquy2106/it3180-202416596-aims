# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [1.1.0] - 2026-12-27
### Added
- `Cart.sort_by_title()` và `Cart.sort_by_cost()` sắp xếp đĩa DVD trong giỏ hàng.
- `aims.search.search_by_category()` tìm kiếm đĩa DVD theo thể loại.

## [1.0.1] - 2026-12-27
### Fixed
- `search_by_title()` không phân biệt chữ hoa/thường khi tìm kiếm tiêu đề (#21).

## [1.0.0] - 2026-12-27
### Added
- `Cart.print_cart()` hiển thị chi tiết giỏ hàng và xử lý trường hợp giỏ hàng trống.
- `aims.search.search_by_title()` tìm kiếm đĩa DVD theo tiêu đề.
- `Cart.total_cost_with_discount()` tính tổng tiền sau giảm giá kèm kiểm tra đầu vào.
- Thông báo tiếng Việt khi thêm đĩa DVD vào giỏ hàng.
- Bộ kiểm thử đơn vị trong `tests/test_cart.py` (4 unit tests).
- Mẫu Pull Request (`.github/pull_request_template.md`) và tài liệu Use Case (`docs/use-case.md`).

### Fixed
- Giỏ hàng nhận thêm đĩa thứ 21 vượt giới hạn `MAX_NUMBERS_ORDERED` (#8).
- Sai công thức tính giảm giá và thiếu kiểm tra phần trăm hợp lệ trong `total_cost_with_discount()`.
