# Giải thích rõ tại sao biến total_budget không cộng dồn được mà chỉ giữ lại giá trị của lần nhập cuối cùng.
# Chỉ ra lỗi logic kinh điển liên quan đến vòng lặp và gán giá trị.

# Nguyên nhân lỗi
# Biến:total_budget = 0 được đặt bên trong vòng lặp.Điều này khiến: mỗi lần lặp --> biến bị tạo lại, tổng cũ bị xóa, không thể cộng dồn dữ liệu.

print("----- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG -----")
total_budget = 0
for employee_number in range(1, 4):

    print("\nĐang xử lý nhân viên số", employee_number)

    salary = int(input("Nhập mức lương (VNĐ): "))

    total_budget = total_budget + salary

print("\n==> KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ:", total_budget, "VNĐ")