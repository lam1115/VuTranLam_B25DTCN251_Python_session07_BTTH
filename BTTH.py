raw_input = " nGuyen vaN aN ; 2004 "

while True:
    print("\n===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình")
    print("------------------------------------")

    choice = input("Nhập lựa chọn của bạn (1-4): ")

    match choice:
        case "1":
            print(f"\nChuỗi dữ liệu gốc hiện tại: '{raw_input}'")
        case "2":
            parts = raw_input.split(";")
            full_name = parts[0].strip().title()
            birth_year = int(parts[1].strip())
            age = 2026 - birth_year

            print("\n[KẾT QUẢ CHUẨN HÓA DỮ LIỆU]")
            print(f"- Họ và tên: {full_name}")
            print(f"- Tuổi hiện tại: {age} tuổi")
        case "3":
            parts = raw_input.split(";")
            full_name = parts[0].strip().title()
            birth_year = parts[1].strip()
            name_parts = full_name.split()
            ho = name_parts[0]
            ten_chinh = name_parts[-1]
            ten_dem = " ".join(name_parts[1:-1])
            email = ten_chinh.lower() + ho.lower() + "@company.com"
            ma_id = ten_chinh[:2].upper() + birth_year[-2:]

            print("\n========== THẺ THÀNH VIÊN ==========")
            print(f"Họ và tên : {full_name}")
            print(f"Họ        : {ho}")
            print(f"Tên đệm   : {ten_dem}")
            print(f"Tên chính : {ten_chinh}")
            print(f"Mã ID     : {ma_id}")
            print(f"Email     : {email}")
            print("====================================")
        case "4":
            print("\nChương trình đã dừng!")
            break
        case _:
            print("\nLựa chọn không hợp lệ, vui lòng nhập lại!")
