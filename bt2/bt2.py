class NetflixAccount:
    platform_name = "Netflix"
    max_profiles = 5

    def __init__(self, email: str):
        self.email = email
        self.__password = ""  # Thuộc tính private (Name mangling)
        self.__plan = "Basic"  # Thuộc tính private, mặc định ban đầu là Basic
        self.profiles = []  # Danh sách lưu trữ tên các profile


    @property
    def password(self) -> str:
        """Property Getter: Che giấu mật khẩu gốc, luôn trả về chuỗi ẩn danh."""
        return "********"

    @password.setter
    def password(self, new_password: str):
        """Property Setter: Kiểm tra độ dài mật khẩu trước khi thay đổi."""
        if len(new_password) < 6:
            raise ValueError("Password is too short. Phải có ít nhất 6 ký tự.")
        self.__password = new_password

    @property
    def plan(self) -> str:
        """Property Getter (Read-only): Chỉ cho phép xem gói cước, không cho sửa trực tiếp."""
        return self.__plan


    @staticmethod
    def validate_email(email: str) -> bool:
        """Static Method: Kiểm tra định dạng email độc lập, không phụ thuộc vào trạng thái đối tượng."""
        return "@" in email and "." in email

    @classmethod
    def update_max_profiles(cls, new_limit: int):
        """Class Method: Thay đổi chính sách giới hạn profile áp dụng đồng bộ toàn hệ thống."""
        if new_limit < 1:
            print("Lỗi: Giới hạn profile tối thiểu phải là 1.")
            return
        cls.max_profiles = new_limit
        print(f"Đã cập nhật giới hạn Profile toàn hệ thống thành [{cls.max_profiles}].")


    def add_profile(self, profile_name: str):
        """Instance Method: Thêm profile mới cho riêng tài khoản hiện tại."""
        if len(self.profiles) >= NetflixAccount.max_profiles:
            print(f"Thêm thất bại! Đã đạt giới hạn số lượng Profile tối đa ({NetflixAccount.max_profiles}) trên tài khoản này.")
            return
        
        cleaned_name = profile_name.strip()
        if not cleaned_name:
            print("Lỗi: Tên profile không được để trống.")
            return
            
        self.profiles.append(cleaned_name)
        print(f"Thêm profile '{cleaned_name}' thành công!")

    def upgrade_plan(self, new_plan: str):
        """Instance Method: Phương thức nghiệp vụ duy nhất để thay đổi gói cước hợp lệ."""
        valid_plans = ["Basic", "Standard", "Premium"]
        if new_plan not in valid_plans:
            print(f"Lỗi: Gói cước không hợp lệ! Vui lòng chọn một trong các gói: {', '.join(valid_plans)}.")
            return
        
        self.__plan = new_plan
        print(f"Tài khoản đã được cập nhật thành công lên gói: {self.__plan}.")

    def display_info(self):
        """Instance Method: Hiển thị chi tiết thông tin tài khoản hiện tại."""
        print(f"Nền tảng: {NetflixAccount.platform_name}")
        print(f"Email: {self.email}")
        print(f"Mật khẩu: {self.password}")  # Gọi qua property để lấy chuỗi ẩn danh
        print(f"Gói cước hiện tại: {self.plan}")
        print(f"Danh sách Profile ({len(self.profiles)}/{NetflixAccount.max_profiles}): {self.profiles}")


def main():
    current_account = None

    while True:
        print("\n===== NETFLIX ACCOUNT MANAGER =====")
        print("1. Đăng ký tài khoản mới")
        print("2. Xem thông tin tài khoản")
        print("3. Thêm người xem")
        print("4. Nâng cấp gói cước")
        print("5. Cập nhật chính sách Netflix")
        print("6. Thoát chương trình")
        print("===================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            print("\n--- ĐĂNG KÝ TÀI KHOẢN MỚI ---")
            email = input("Nhập Email: ").strip()
            
            if not NetflixAccount.validate_email(email):
                print("Lỗi: Email không hợp lệ, vui lòng chứa ký tự '@' và '.'.")
                continue
                
            password_input = input("Nhập Mật khẩu (tối thiểu 6 ký tự): ")
            
            try:
                temp_account = NetflixAccount(email=email)
                temp_account.password = password_input  # Gọi qua setter để kích hoạt validate
                current_account = temp_account  # Đăng ký thành công, gán vào tài khoản hiện hành
                print("Đăng ký tài khoản Netflix thành công!")
            except ValueError as e:
                print(f"Lỗi bảo mật mật khẩu: {e}")

        elif choice in ["2", "3", "4"]:
            if current_account is None:
                print("\nCảnh báo: Vui lòng đăng ký tài khoản trước (Chức năng 1).")
                continue

            if choice == "2":
                print("\n--- THÔNG TIN TÀI KHOẢN ---")
                current_account.display_info()

            elif choice == "3":
                print("\n--- THÊM NGƯỜI XEM ---")
                profile_name = input("Nhập tên Profile mới (VD: Bo Me, Con Gai): ")
                current_account.add_profile(profile_name)

            elif choice == "4":
                print("\n--- NÂNGCẤP GÓI CƯỚC ---")
                print("Các gói cước hiện có: Basic | Standard | Premium")
                new_plan = input("Nhập tên gói muốn chọn: ").strip()
                current_account.upgrade_plan(new_plan)

        elif choice == "5":
            print("\n--- CẬP NHẬT CHÍNH SÁCH NETFLIX (ADMIN ONLY) ---")
            print(f"Giới hạn Profile hiện tại toàn cầu: {NetflixAccount.max_profiles}")
            try:
                new_limit = int(input("Nhập giới hạn số lượng Profile tối đa mới: "))
                NetflixAccount.update_max_profiles(new_limit)  # Gọi qua class method
            except ValueError:
                print("Lỗi: Vui lòng nhập một số nguyên hợp lệ.")

        elif choice == "6":
            print("\nCảm ơn bạn đã sử dụng Netflix Account Manager! Hẹn gặp lại.")
            break
        else:
            print("\nLựa chọn không hợp lệ! Vui lòng chọn chính xác từ 1 đến 6.")

if __name__ == "__main__":
    main()