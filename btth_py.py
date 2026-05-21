# 4.1. Nhập số lượng nhân viên
so_luong = int(input("Nhập số lượng nhân viên: "))

# Sử dụng vòng lặp for để duyệt qua số lượng nhân viên
for i in range(so_luong):
    print()  # Tạo khoảng trống giữa các nhân viên giống mẫu
    
    # Sử dụng vòng lặp while kết hợp break để đảm bảo nhập đúng định dạng dữ liệu
    while True:
        # 4.2. Nhập thông tin nhân viên
        ten = input("Nhập tên nhân viên: ")
        ngay_lam = int(input("Nhập số ngày làm: "))
        break  # Thỏa mãn yêu cầu có từ khóa break để thoát vòng lặp nhập
    
    # 4.3. Kiểm tra dữ liệu hợp lệ
    if ngay_lam < 0 or ngay_lam > 22:
        print("Dữ liệu không hợp lệ")
        continue  # Bỏ qua nhân viên hiện tại, chuyển sang người tiếp theo
        
    # 4.4. Kiểm tra nhân viên nghỉ toàn bộ
    if ngay_lam == 0:
        print("Nhân viên nghỉ toàn bộ tháng")
        continue  # Bỏ qua không in dấu * và thống kê
        
    # 4.5. Hiển thị biểu đồ bằng Nested loop (Vòng lặp lồng nhau)
    print(f"{ten}: ", end="")
    for dòng in range(1):
        for cột in range(ngay_lam):
            print("*", end="")
    print()  # Xuống dòng sau khi kết thúc biểu đồ
    
    # 4.6. Thống kê mức độ làm việc bằng cấu trúc if / elif / else
    if ngay_lam >= 18:
        print("Làm việc chăm chỉ")
    elif ngay_lam < 10:
        print("Làm việc ít")
    else:
        print("Làm việc bình thường")
