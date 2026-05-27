
total_cost = int(input("Nhập tổng tiền hoá đơn ban đầu: "))

if(total_cost >= 500000):
    discount = total_cost * 10 / 100
else: 
    discount = 0

print("--- HOÁ ĐƠN THANH TOÁN RIKKEI STORE ---")
print(f"Số tiền được giảm giá: {discount}")
print(f"Tổng tiền khách phải trả: {total_cost - discount}")
