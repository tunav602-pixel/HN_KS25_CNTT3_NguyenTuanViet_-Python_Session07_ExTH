from datetime import datetime
import random
import random
import string


raw_input = "   nGuyen vaN aN  ;  2004   "
list_staff = []

while True:
    try:
        choice = int(input("""
===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====
1. Hiển thị chuỗi dữ liệu gốc
2. Chuẩn hóa Họ tên và tính Tuổi
3. Tạo Mã ID và Email tự động
4. Thoát chương trình
=====================================
Nhập lựa chọn của bạn (1-4):"""))
        if choice <= 0 or choice > 4:
            print("\nMenu không có lựa chọn này! Vui lòng nhập từ 1 đến 4.")
            continue  

        match choice:
            case 1:
                print(f"Chuỗi thô: {raw_input}")
            case 2:
                infor = raw_input.split(";")
                name = infor[0].strip().title()
                birth_year = infor[1].strip()
                age = datetime.now().year - int(birth_year)
                print(f"""=== THÔNG TIN NGƯỜI DÙNG ===
                      {'Họ tên':<10} : {name}
                      {'Tuổi' :<10} : {age}""")
            case 3:
                # id = f"HV{datetime.now().strftime("%Y%m%d%H%M%S")}"
                # random_string = "".join(random.choices(string.ascii_lowercase, k=8))
                # email = random_string + "@gmail.com"

                # print(f"""
                # === THÔNG TIN NGƯỜI DÙNG ===
                # {'Mã ID':<10} : {id}
                # {'Email':<10} : {email}
                # {'Họ tên':<10} : {name}
                # {'Tuổi' :<10} : {age}
                # """)
                element_name = name.split(" ")
                id = name[-2::1] + birth_year[2:5]
                email = element_name[0][0].lower() + element_name[1][0].lower() + element_name[2].lower() + "@comapy.com"
                print(f"""
                === THÔNG TIN NGƯỜI DÙNG ===
                {'Mã ID':<10} : {id.upper()}
                {'Email':<10} : {email}
                {'Họ tên':<10} : {name}
                {'Tuổi' :<10} : {age}
                """)

            case 4:
                print("Tạm biệt! ")
                break
    except ValueError:
        print("Vui lòng nhập một số hợp lệ!")