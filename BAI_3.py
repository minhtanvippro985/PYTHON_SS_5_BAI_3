raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "


while True:
    choice = input("""
    ===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====
    1. Hiển thị chuỗi dữ liệu gốc
    2. Chuẩn hóa dữ liệu và in báo cáo
    3. Tìm kiếm nhân viên theo mã ID
    4. Thoát chương trình
    """)
    match choice:
        case "1":
            print("Đã chọn hiển thị dữ liệu gốc")
            print(raw_data)
        case "2":
            employees = raw_data.split("|")
            for employee in employees:
                employee_info = employee.split(";")
                # print(employee_info[0] , employee_info[1] , employee_info[2] , employee_info[3])
                employ_id = employee_info[0].strip().upper()
                employ_name = employee_info[1].strip().lower().title()
                employee_phonenumber = employee_info[2].replace("-", "").replace(" ", "")


                if not employee_phonenumber.isdigit():
                    print("Sai định dạng")
                else:
                    hidden_phonenumber = "*" * 6 + employee_phonenumber[6:]
                    print(f"""
                    Mã nhân viên : {employ_id}
                    Họ tên : {employ_name}
                    Số điện thoại : {hidden_phonenumber}
                    """)
        case "3":
            find_input = input("Nhập mã bạn muốn tìm: ").strip().upper() 
            employees = raw_data.split("|")
            found = False 

            for employee in employees:
               
                if not employee.strip():
                    continue
                    
                employee_info = employee.split(";")
                
                # Kiểm tra nếu không đủ 3 trường thông tin thì bỏ qua để tránh crash
                if len(employee_info) < 3:
                    continue

                employ_id = employee_info[0].strip().upper()
                employ_name = employee_info[1].strip().lower().title()
                employee_phonenumber = employee_info[2].replace("-", "").replace(" ", "")

                if employ_id == find_input:
                    hidden_phonenumber = "*" * 6 + employee_phonenumber[6:] if len(employee_phonenumber) >= 6 else "SĐT không hợp lệ"
                    
                    print(f"""
                    Mã nhân viên   : {employ_id}
                    Họ tên         : {employ_name}
                    Số điện thoại  : {hidden_phonenumber}
                    """)
                    found = True
                    break 

            if not found:
                print(f" Không tìm thấy nhân viên có mã: {find_input}")
        case "4":
            print("Đã thoát chương trình")
            break
        case _:
            print("Đề nghị nhập đúng chức năng")
                