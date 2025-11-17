from bankaccount.utils import load_accounts, register, login, deposit, withdraw, save_accounts

accounts = load_accounts()
current_user = None

def start():
    global current_user
    while True:
        if not current_user:
            print("\n1. Register\n2. Login\n3. Exit")
            choice = input("Choice: ")
            if choice == "1":
                current_user = register(accounts)
            elif choice == "2":
                current_user = login(accounts)
            elif choice == "3":
                break
        else:
            print("\n1. Deposit\n2. Withdraw\n3. View Balance\n4. Logout")
            choice = input("Choice: ")
            if choice == "1":
                amount = int(input("Amount: "))
                deposit(current_user, amount)
                save_accounts(accounts)
            elif choice == "2":
                amount = int(input("Amount: "))
                withdraw(current_user, amount)
                save_accounts(accounts)
            elif choice == "3":
                print(f"Balance: {current_user.balance}")
            elif choice == "4":
                current_user = None
            else:
                print("Invalid choice")
