"""
            PHẦN 1: TÀI LIỆU THIẾT KẾ LỚP (CLASS DESIGN DOCUMENT)
1. Class Attributes (Thuộc tính Lớp):
   - service_charge (float): Lưu trữ mức phụ phí dịch vụ chung áp dụng đồng bộ
     cho tất cả các món đồ uống trên toàn hệ thống (mặc định ban đầu là 0.0).

2. Instance Attributes (Thuộc tính Đối tượng):
   - item_id (str - public): Mã định danh duy nhất của món đồ uống.
   - item_name (str - public): Tên của món đồ uống.
   - __base_price (int - private): Giá gốc của đồ uống, được che giấu bảo mật
     để tránh việc sửa đổi tùy tiện từ bên ngoài.
   - __is_available (bool - private): Trạng thái bán của đồ uống (mặc định ban đầu 
     là True - Đang bán).

3. Methods (Các Phương thức):
   - __init__(self, item_id, item_name, base_price):
     + Khởi tạo các giá trị ban đầu cho mã món (chuẩn hóa in hoa), tên món
       (chuẩn hóa viết hoa chữ cái đầu), giá gốc.
     + Trạng thái __is_available mặc định đặt là True khi tạo mới.
   
   - Getters/Setters:
     + @property base_price: Trả về giá trị private __base_price.
     + @base_price.setter: Nhận vào giá mới, kiểm tra điều kiện lớn hơn 0.
       Nếu hợp lệ mới tiến hành cập nhật; ngược lại, báo lỗi và giữ nguyên giá cũ.
     + @property is_available: Trả về trạng thái bán thực tế của món.
       Không xây dựng setter để tránh việc can thiệp gán giá trị trực tiếp.

   - Instance Methods:
     + toggle_availability(self): Không nhận tham số ngoài self. Thực hiện đảo
       ngược trạng thái bán (__is_available) của chính đối tượng đó.
     + calculate_selling_price(self): Không nhận tham số ngoài self. Trả về giá
       niêm yết cuối cùng bằng công thức: Giá gốc + (Giá gốc * service_charge).

   - Class Methods:
     + update_service_charge(cls, new_rate): Nhận tham số cls và new_rate (float).
       Thực hiện cập nhật mức phí dịch vụ chung trên biến lớp service_charge.

   - Static Methods:
     + is_valid_item_id(item_code): Nhận tham số độc lập item_code (str).
       Kiểm tra định dạng: chuỗi dài đúng 4 ký tự, 2 ký tự đầu là chữ cái viết hoa,
       2 ký tự sau là chữ số. Trả về True/False.
"""

import sys
import time
from tabulate import tabulate

class MenuItem:
    # Class Attribute - Phụ phí dịch vụ toàn hệ thống (Mặc định: 0.0 tương đương 0%)
    service_charge = 0.0

    def __init__(self, item_id: str, item_name: str, base_price: int):
        self.item_id = item_id.strip().upper()
        self.item_name = item_name.strip().title()
        self.__base_price = base_price
        self.__is_available = True

    # --- GETTERS & SETTERS (Đóng gói an toàn) ---
    @property
    def base_price(self) -> int:
        """Getter trả về giá trị giá gốc của đồ uống."""
        return self.__base_price

    @base_price.setter
    def base_price(self, new_price: int):
        """Setter thay đổi giá gốc có kiểm tra tính hợp lệ."""
        if new_price > 0:
            self.__base_price = new_price
            print("Cap nhat gia goc thanh cong!")
        else:
            print("Gia do uong phai lon hon 0!")
            print("Gia cu duoc giu nguyen.")

    @property
    def is_available(self) -> bool:
        """Getter trả về trạng thái đang bán hay hết hàng."""
        return self.__is_available

    @staticmethod
    def is_valid_item_id(item_code: str) -> bool:
        """
        Quy định mã món hợp lệ:
        - Độ dài đúng bằng 4 ký tự.
        - 2 ký tự đầu phải là chữ cái viết hoa (ví dụ: CF, TE, JU).
        - 2 ký tự sau phải là số (ví dụ: 01, 02, 99).
        """
        if len(item_code) != 4:
            return False
        
        prefix = item_code[:2]
        suffix = item_code[2:]
        
        # Kiểm tra 2 ký tự đầu phải là chữ cái viết hoa
        if not (prefix.isalpha() and prefix.isupper()):
            return False
            
        # Kiểm tra 2 ký tự sau phải là số
        if not suffix.isdigit():
            return False
            
        return True

    # --- CLASS METHOD (Cập nhật phụ phí dịch vụ) ---
    @classmethod
    def update_service_charge(cls, new_rate: float):
        """Thay đổi mức phụ phí dịch vụ chung trên phạm vi toàn bộ thực đơn."""
        cls.service_charge = new_rate

    # --- INSTANCE METHODS (Nghiệp vụ đối tượng) ---
    def toggle_availability(self):
        """Đảo ngược trạng thái hoạt động của sản phẩm."""
        self.__is_available = not self.__is_available

    def calculate_selling_price(self) -> int:
        """Tính giá niêm yết dựa trên công thức quy định."""
        selling_price = self.__base_price + (self.__base_price * MenuItem.service_charge)
        return int(selling_price)


def get_integer_input(prompt: str, min_val: int = None) -> int:
    """Yêu cầu người dùng nhập đúng định dạng số nguyên và kiểm tra giới hạn dưới."""
    while True:
        try:
            val = int(input(prompt).strip())
            if min_val is not None and val < min_val:
                print(f"Loi: Vui long nhap gia tri lon hon hoac bang {min_val}!")
                continue
            return val
        except ValueError:
            print("Loi: Gia tri nhap vao phai la so nguyen!")


def get_float_input(prompt: str, min_val: float = None, max_val: float = None) -> float:
    """Yêu cầu người dùng nhập đúng số thực và kiểm tra khoảng giá trị."""
    while True:
        try:
            val = float(input(prompt).strip())
            if min_val is not None and val < min_val:
                print(f"Loi: Vui long nhap so thuc lon hon hoac bang {min_val}!")
                continue
            if max_val is not None and val > max_val:
                print(f"Loi: Vui long nhap so thuc nho hon hoac bang {max_val}!")
                continue
            return val
        except ValueError:
            print("Loi: Gia tri nhap vao phai la so thuc!")

def xem_thuc_don(menu_db: list[MenuItem]):
    """Chức năng 1: Xem thực đơn và giá niêm yết dưới dạng bảng sử dụng tabulate."""
    print("\n--- THUC DON RIKKEI COFFEE ---")
    if not menu_db:
        print("Thuc don hien dang trong!")
        return

    headers = ["STT", "Ma mon", "Ten mon", "Trang thai", "Gia niem yet (VND)"]
    table_data = []

    for idx, item in enumerate(menu_db, 1):
        status_str = "Dang ban" if item.is_available else "Het hang"
        selling_price = item.calculate_selling_price()
        formatted_price = f"{selling_price:,}"
        table_data.append([idx, item.item_id, item.item_name, status_str, formatted_price])

    print(tabulate(table_data, headers=headers, tablefmt="grid"))


def them_mon_moi(menu_db: list[MenuItem]):
    """Chức năng 2: Thêm món mới vào thực đơn sau khi kiểm tra mã món và kiểm tra trùng."""
    print("\n--- THEM MON MOI VAO MENU ---")
    item_id = input("Nhap ma mon (Vi du: CF03): ").strip()
    
    # Kiểm định cấu trúc mã món thông qua Static Method độc lập
    if not MenuItem.is_valid_item_id(item_id):
        print("\nMa mon khong hop le!")
        print("Ma mon phai gom 2 chu cai in hoa va 2 chu so. Vi du: CF01.")
        return

    item_id_upper = item_id.upper()
    duplicate = any(item.item_id == item_id_upper for item in menu_db)
    if duplicate:
        print("\nLoi: Ma mon nay da ton tai trong thuc don!")
        print("Vui long su dung ma mon khac.")
        return

    item_name = input("Nhap ten mon: ").strip()
    if not item_name:
        print("Loi: Ten mon do uong khong duoc bo trong!")
        return

    base_price = get_integer_input("Nhap gia goc (VND): ", min_val=1)

    new_item = MenuItem(item_id_upper, item_name, base_price)
    menu_db.append(new_item)
    print("\nThem mon moi thanh cong!")


def cap_nhat_trang_thai(menu_db: list[MenuItem]):
    """Chức năng 3: Tìm món ăn theo mã và đảo ngược trạng thái kinh doanh của món đó."""
    print("\n--- CAP NHAT TRANG THAI MON ---")
    item_id = input("Nhap ma mon can cap nhat: ").strip().upper()
    
    found_item = next((item for item in menu_db if item.item_id == item_id), None)
    
    if not found_item:
        print("Loi: Khong tim thay mon do uong co ma vua nhap!")
        return

    found_item.toggle_availability()
    
    status_text = "DANG BAN!" if found_item.is_available else "HET HANG!"
    print(f">> Da cap nhat {found_item.item_name} thanh {status_text}")


def dieu_chinh_gia_goc(menu_db: list[MenuItem]):
    """Chức năng 4: Cập nhật giá gốc của một món ăn thông qua bộ lọc setter."""
    print("\n--- DIEU CHINH GIA GOC CUA MON ---")
    item_id = input("Nhap ma mon can doi gia: ").strip().upper()
    
    found_item = next((item for item in menu_db if item.item_id == item_id), None)
    
    if not found_item:
        print("Loi: Khong tim thay mon do uong co ma vua nhap!")
        return

    new_price = get_integer_input("Nhap gia tien moi: ")
    
    found_item.base_price = new_price


def cap_nhat_phu_phi():
    """Chức năng 5: Cập nhật phụ phí dịch vụ toàn hệ thống bằng Class Method."""
    print("\n--- CAP NHAT PHU PHI DICH VU TOAN HE THONG ---")
    current_percentage = int(MenuItem.service_charge * 100)
    print(f"Phu phi hien tai: {current_percentage}%")
    
    new_rate = get_float_input("Nhap phu phi moi. Vi du 0.1 tuong ung 10%: ", min_val=0.0, max_val=1.0)
    
    MenuItem.update_service_charge(new_rate)
    print("Cap nhat phu phi dich vu thanh cong!")


def main():
    menu_db: list[MenuItem] = [
        MenuItem("CF01", "Ca Phe Den", 30000),
        MenuItem("CF02", "Bac Xiu", 45000),
        MenuItem("TE01", "Tra Dao Cam Sa", 50000)
    ]

    while True:
        print("\n" + "="*19 + " HE THONG QUAN LY THUC DON RIKKEI COFFEE " + "="*19)
        print("1. Xem thuc don & Gia niem yet")
        print("2. Them mon moi vao menu")
        print("3. Cap nhat trang thai (Het hang/Con hang)")
        print("4. Dieu chinh gia goc cua mon")
        print("5. Cap nhat phu phi dich vu toan he thong")
        print("6. Thoat chuong trinh")
        print("=" * 80)
        
        choice = input("Chon chuc nang (1-6): ").strip()

        if choice == '1':
            xem_thuc_don(menu_db)

        elif choice == '2':
            them_mon_moi(menu_db)

        elif choice == '3':
            cap_nhat_trang_thai(menu_db)

        elif choice == '4':
            dieu_chinh_gia_goc(menu_db)

        elif choice == '5':
            cap_nhat_phu_phi()

        elif choice == '6':
            print("\nCam on ban da su dung he thong Rikkei Coffee!")
            print("Tam biet!")
            sys.exit(0)

        else:
            print("Loi: Chuc nang chon khong hop le! Vui long chon tu 1 den 6.")

main()