total_employees = int(input("Nhập số lượng nhân viên cần kiểm tra: "))

for i in range(1, total_employees + 1):
    print(f"\n--- Nhập thông tin nhân viên {i} ---")
    employee_name = input("Nhập tên nhân viên: ")
    working_days = int(input("Nhập số ngày làm việc trong tháng (0 -> 22): "))
    
    if working_days < 0 or working_days > 22:
        print("Dữ liệu không hợp lệ")
        continue
        
    print(f"\nKết quả đánh giá nhân viên: {employee_name}")
    
    if working_days == 0:
        print("Nhân viên nghỉ toàn bộ tháng")
        
    print("Biểu đồ ngày làm việc: ", end="")
    for row in range(1):
        for day in range(working_days):
            print("*", end="")
    print()
    
    if working_days >= 18:
        print("Đánh giá: Làm việc chăm chỉ")
    elif working_days < 10:
        print("Đánh giá: Làm việc ít")
    else:
        print("Đánh giá: Làm việc bình thường")