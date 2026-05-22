tong_tien = int(input("Nhập tổng tiền hóa đơn ban đầu: "))

if tong_tien >= 500000:
    giam_gia = int(tong_tien * 0.1)
else:
    giam_gia = 0

thuc_tra = tong_tien - giam_gia

print(f"Số tiền được giảm giá: {giam_gia} VND")
print(f"Tổng tiền khách phải trả: {thuc_tra} VND")