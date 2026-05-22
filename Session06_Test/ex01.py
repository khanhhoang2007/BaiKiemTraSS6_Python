# Câu 1: Khởi động - Tính tiền thanh toán
price = float(input("Nhập vào đơn giá của một sản phẩm: "))
quantity = int(input("Nhập vào số lượng mua: "))

total = price * quantity
if total >= 1000000:
    total_price: float = total - (total * 0.9)
    total: float = total * 0.9
    print(f"Bạn được giảm giá: {total_price:,.0f}VNĐ")
else:
    print("Bạn không được giảm giá")

print(f"Tổng tiền của bạn là: {total:,.0f}VNĐ")
    