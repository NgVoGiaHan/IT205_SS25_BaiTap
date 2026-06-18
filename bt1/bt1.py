import os

class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number: str, account_name: str):
        # Instance attributes (Thuộc tính private cấp đối tượng)
        self.__account_number = account_number
        self.__account_name = account_name.strip().upper()
        self.__balance = 0  # Số dư mặc định ban đầu bằng 0

    @property
    def balance(self):
        """Getter cho balance: Chỉ cho phép đọc số dư, không có setter."""
        return self.__balance

    @property
    def account_name(self):
        """Getter cho account_name."""
        return self.__account_name

    @account_name.setter
    def account_name(self, new_name: str):
        """Setter cho account_name: Chuẩn hóa dữ liệu và bắt bẫy tên rỗng."""
        cleaned_name = new_name.strip()
        if not cleaned_name:
            print("Lỗi: Tên tài khoản không được để trống!")
            return
        self.__account_name = cleaned_name.upper()
        print(f"Cập nhật thành công. Tên mới: {self.__account_name}")

    @property
    def account_number(self):
        """Getter cho account_number."""
        return self.__account_number

    @staticmethod
    def validate_account_number(account_number: str) -> bool:
        """Static Method: Kiểm tra số tài khoản có đúng 10 chữ số hay không."""
        return account_number.isdigit() and len(account_number) == 10

    @classmethod
    def update_transaction_fee(cls, new_fee: int):
        """Class Method: Cập nhật phí giao dịch áp dụng cho toàn hệ thống."""
        if new_fee < 0:
            print("Lỗi: Phí giao dịch không được âm!")
            print(f"Phí giao dịch hiện tại vẫn là: {cls.transaction_fee:,} VND")
            return
        cls.transaction_fee = new_fee
        print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {cls.transaction_fee:,} VND")

    def deposit(self, amount: int):
        """Nạp tiền vào tài khoản."""
        if amount <= 0:
            print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")
            return
        self.__balance += amount
        print(f"Nạp tiền thành công: +{amount:,} VND")
        print(f"Số dư mới: {self.balance:,} VND")

    def withdraw(self, amount: int):
        """Rút tiền từ tài khoản (Tính cả phí giao dịch)."""
        if amount <= 0:
            print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")
            return
        
        total_deduction = amount + BankAccount.transaction_fee
        if self.__balance < total_deduction:
            print("Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch.")
            print(f"Số dư hiện tại: {self.balance:,} VND")
            return
        
        self.__balance -= total_deduction
        print(f"Rút tiền thành công: -{amount:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")
        print(f"Số dư mới: {self.balance:,} VND")

    def display_info(self):
        """Hiển thị thông tin tài khoản hiện tại."""
        print(f"Ngân hàng: {BankAccount.bank_name}")
        print(f"Số tài khoản: {self.__account_number}")
        print(f"Tên chủ tài khoản: {self.__account_name}")
        print(f"Số dư hiện tại: {self.balance:,} VND")
        print(f"Phí giao dịch hệ thống: {BankAccount.transaction_fee:,} VND")

def main():
    current_account = None

    while True:
        print("\n===== VIETCOMBANK DIGIBANK SIMULATOR =====")
        print("1. Mở tài khoản mới")
        print("2. Xem thông tin tài khoản")
        print("3. Giao dịch Nạp / Rút tiền")
        print("4. Cập nhật Tên chủ tài khoản")
        print("5. Đổi phí giao dịch hệ thống")
        print("6. Thoát chương trình")
        print("==========================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            print("\n--- MỞ TÀI KHOẢN MỚI ---")
            while True:
                acc_num = input("Nhập số tài khoản 10 chữ số: ").strip()
                if BankAccount.validate_account_number(acc_num):
                    break
                print("Số tài khoản không hợp lệ!")
                print("Số tài khoản phải gồm đúng 10 chữ số.")
            
            acc_name = input("Nhập tên chủ tài khoản: ")
            # Khởi tạo instance mới
            current_account = BankAccount(account_number=acc_num, account_name=acc_name)
            print("Mở tài khoản thành công!")
            print(f"Số tài khoản: {current_account.account_number}")
            print(f"Tên chủ tài khoản: {current_account.account_name}")

        elif choice in ["2", "3", "4"]:
            # Bẫy Edge Case 4: Thao tác khi chưa có đối tượng
            if current_account is None:
                print("\nHệ thống chưa có thông tin tài khoản.")
                print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
                continue

            if choice == "2":
                print("\n--- THÔNG TIN TÀI KHOẢN ---")
                current_account.display_info()

            elif choice == "3":
                print("\n--- GIAO DỊCH NẠP / RÚT TIỀN ---")
                print("1. Nạp tiền")
                print("2. Rút tiền")
                sub_choice = input("Chọn loại giao dịch (1-2): ").strip()
                
                try:
                    amount = int(input("Nhập số tiền giao dịch: "))
                    if sub_choice == "1":
                        current_account.deposit(amount)
                    elif sub_choice == "2":
                        current_account.withdraw(amount)
                    else:
                        print("Lựa chọn không hợp lệ.")
                except ValueError:
                    print("Lỗi: Vui lòng nhập số tiền hợp lệ (kiểu số nguyên).")

            elif choice == "4":
                print("\n--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")
                new_name = input("Nhập tên mới: ")
                current_account.account_name = new_name  # Gọi qua setter

        elif choice == "5":
            print("\n--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
            print(f"Phí giao dịch hiện tại: {BankAccount.transaction_fee:,} VND")
            try:
                new_fee = int(input("Nhập phí giao dịch mới: "))
                BankAccount.update_transaction_fee(new_fee) # Gọi class method
            except ValueError:
                print("Lỗi: Phí giao dịch phải là một số nguyên.")

        elif choice == "6":
            print("\nCảm ơn bạn đã sử dụng Vietcombank Digibank!")
            break
        else:
            print("\nLựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 6.")

if __name__ == "__main__":
    main()