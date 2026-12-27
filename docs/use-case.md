# Biểu đồ Use Case – AIMS-mini

## Tác nhân (Actors)
- **Customer (Khách hàng):** người mua sắm đĩa DVD trên hệ thống AIMS-mini.

## Các Use Case chính
1. **Thêm đĩa DVD vào giỏ hàng** (`Cart.add_dvd`)
2. **Xóa đĩa DVD khỏi giỏ hàng** (`Cart.remove_dvd`)
3. **Xem chi tiết giỏ hàng & tổng chi phí** (`Cart.print_cart`, `Cart.total_cost`)
4. **Tìm kiếm đĩa DVD theo tiêu đề** (`search_by_title`)

## Biểu đồ Mermaid
```mermaid
flowchart LR
    Customer(["Customer"])
    UC1("Thêm DVD vào giỏ hàng")
    UC2("Xóa DVD khỏi giỏ hàng")
    UC3("Xem chi tiết & tổng tiền giỏ hàng")
    UC4("Tìm kiếm DVD theo tiêu đề")

    Customer --> UC1
    Customer --> UC2
    Customer --> UC3
    Customer --> UC4
```
