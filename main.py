import uuid
from datetime import datetime, timezone


class Transaction:
    def __init__(self, idd: uuid, typee: str, sender_name: str, receiver_name: str, amount: int, status: str, datetimee: datetime):
        self.idd = idd
        self.typee = typee
        self.sender_name = sender_name
        self.receiver_name = receiver_name
        self.amount = amount
        self.status = status
        self.datetimee = datetimee

    def __str__(self):
        return (f"Id: {str(self.idd)}\n"
                f"Type: {self.typee}\n"
                f"Sender name: {self.sender_name}\n"
                f"Receiver name: {self.receiver_name}\n"
                f"Amount: {self.amount}\n"
                f"Status: {self.status}\n"
                f"Datetime: {self.datetimee}")

class BankAccount:
    def __init__(self, idd: uuid, name: str, account_number: str, balance: int, created_at: datetime):
        self.idd = idd
        self.name = name
        self.account_number = account_number
        self.balance = balance
        self.created_at = created_at
        self.transactions: list[Transaction] = []

    def deposit(self, amount: int):
        pass

    def withdraw(self, amount: int):
        pass

    def display_info(self, amount):
        pass

    def record_transaction(self, typee: str, amount: int):
        pass

accounts: list[BankAccount] = []
works: str = """=== Bank System Menu ===
1. Create New Account
2. View All Accounts
3. Search Account
4. Deposit
5. Withdraw
6. View Transactions
7. Delete Account
8. Exit
========================"""
current_acc = None

def create_account():
    print("Siz yangi akkaunt ochmoqchisiz. Quyidagi ma'lumotlarni kiriting: ")

    name: str = input("F. I. Sh.: ")
    account_number: str = input("Akkaunt raqamingiz: ")
    balance: int = int(input("Mavjud balasingiz: "))
    idd: uuid.UUID = uuid.uuid4()
    created_at: datetime = datetime.now(timezone.utc)
    new_acc: BankAccount = BankAccount(
        idd=idd,
        name=name,
        account_number=account_number,
        balance=balance,
        created_at=created_at
    )

    global accounts
    accounts.append(new_acc)


def view_all_accounts():
    for i, acc in enumerate(accounts):
        print(f"{i + 1}. {acc.name}")

    is_end: str = input("Operatsiyani yakunlashni istaysizmi?")
    if is_end == "\n":
        return None

def search_account():
    searched_name = input("Qidirilayotgan account egasini kiriting: ")

    print("===== Natijalar =====")
    for i, acc in enumerate(accounts):
        if searched_name.lower() in acc.name:
            print(f"{i+1}. {str(acc.idd)} - {acc.name} - {acc.account_number}")

    is_end: str = input("Operatsiyani yakunlashni istaysizmi?")
    if is_end == "\n":
        return None

def deposit():
    pass

def withdraw():
    pass

def view_transactions():
    pass

def delete_account():
    global accounts

    acc_num = input("O'chirmoqchi bo'lgan akkaunt raqamini kiriting: ")

    for acc in accounts:
        if acc.account_number == acc_num:
            print(f"{acc.name} nomli akkaunt topildi.")
            confirm = input("Akkauntni o'chirmoqchisizmi? (ha/yo‘q): ").lower()

            if confirm == "ha":
                accounts.remove(acc)
                print("Akkaunt o‘chirildi!")
            else:
                print("O‘chirilmadi")
            return

    print("Bunday akkaunt topilmadi!")


def main_menu():

    while True:
        print()
        print(works)
        choice: int = int(input("Enter your choice: "))

        if choice == 1:
            global  current_acc
            current_acc = create_account()
            print("Akkaunt muvaffiqayatli yaratildi!")
        elif choice == 2:
            print("Barcha akkauntlar ro'yxati: ")
            view = view_all_accounts()
            return view
        elif choice == 3:
            search_account()
        elif choice == 4:
            deposit()
        elif choice == 5:
            withdraw()
        elif choice == 6:
            view_transactions()
        elif choice == 7:
            delete_account()
        else:
            print("Exit")
            break


if __name__ == "__main__":
    main_menu()