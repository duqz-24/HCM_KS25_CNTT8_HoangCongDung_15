from abc import ABC, abstractmethod
class BankAccount(ABC):
    def __init__(self, id, owner_name, bank_name, initial_balance, deposit_amount, withdraw_amount, transaction_fee):
        self.id = id
        self.owner_name = owner_name
        self.bank_name = bank_name
        self.initial_balance = initial_balance
        self.deposit_amount = deposit_amount
        self.withdraw_amount = withdraw_amount
        self.transaction_fee = transaction_fee
        self.final_balance = 0
        self.balance_type = None

    @property
    def final_balance(self):
        return self.final_balance
    @property
    def balance_type(self):
        return self.balance_type

    @abstractmethod
    def calculate_final_banlance(self):
        return (self.final_balance ==  self.initial_balance + self.deposit_amount - self.withdraw_amount - self.transaction_fee ) 
    @abstractmethod
    def classify_balance(self):
        if self.final_balance > 50000000:
            self.balance_type = "Cao"
        elif self.final_balance < 50000000:
            self.balance_type = "Trung bình"
        elif self.final_balance > 5000000 :
            self.balance_type = "Thấp"
        else:
            self.balance_type = "Âm"

class BankAccountManager:
    def __init__(self):
        self.accounts = []

    header = f"{'Mã tài khoản':<10} | {'Tên chủ tài khoản':<20} | {'Tên ngân hàng':<14} | {'Số dư ban đầu':<10} | {'Số tiền nạp':<15} | {'Số tiền rút':<15} | {'Phí giao dịch':<15} | {'Số dư cuối kỳ':<15} | {'Phân loại số dư':<10}"
    def show_all(self):
        print("-"*len(self.header))
        print(self.header)
        for s in self.accounts :
            print(f"{[s.id]:<10} | {[s.owner_name]:<20} | {[s.bank_name]:<14} | {[s.initial_balance]:<10} | {[s.deposit_amount]:<15} | {[s.withdraw_amount]:<15} | {[s.transaction_fee]:<15} | {[s.final_balance]:<15} | {[s.balance_type]:<10}")

    def add_account(self):
        id = input("Nhập mã tài khoản: ")
        name = input("Nhập tên chủ ngân hàng: ")
        bank_name = input("Nhập tên ngân hàng: ")
        balance = input("Nhập số dư ban đầu: ")
        input_cash = input("Nhập số tiền nạp: ")
        output_cash = input("Số tiền rút: ")
        fee = input("Nhập phí giao dịch: ")
        for s in self.accounts:
            s.id = id
            s.owner_name = name
            s.bank_name = bank_name
            s.initial_balance = balance
            s.deposit_amount = input_cash
            s.withdraw_amount = output_cash
            s.transaction_fee = fee
        self.accounts.append()
            
    def menu(self):
        while True:
            choice = input("""
            ==================== MENU ====================
            1. Hiện thị danh sách tài khoản
            2. Thêm tài khoản mới
            3. Cập nhật tài khoản
            4. Xoá tài khoản
            5. Tìm kiếm tài khoản
            6. Thoát chương trình
            ==============================================
            Nhập lựa chọn của bạn: """)

            if choice == '6':
                print("Thoát chương trình")
                break
            elif choice == '1':
                print("Chạy chức năng 1")
                self.show_all()

            # elif choice == '2':
            #     add_account():
            # elif choice == '3':
            #     update_account()
            # elif choice == '4':
            #     delete_account()
            # elif choice == '5':
            #     search_account()
            else:
                print("Vui lòng chọn đúng chức năng có trong MENU!!!")

manager = BankAccountManager()
manager.menu()
            
