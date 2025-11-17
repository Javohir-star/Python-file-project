import json
from bankaccount.bank_account import BankAccount
from bankaccount.transaction import Transaction

ACCOUNTS_FILE = "data/accounts.json"
TRANSACTIONS_FILE = "data/transactions.json"

def save_accounts(accounts):
    with open(ACCOUNTS_FILE, "w") as f:
        json.dump([acc.to_dict() for acc in accounts], f, indent=4)

def load_accounts():
    try:
        with open(ACCOUNTS_FILE, "r") as f:
            data = json.load(f)
        from bankaccount.transaction import Transaction
        return [BankAccount.from_dict(d, Transaction) for d in data]
    except Exception:
        return []

def load_transactions():
    try:
        with open(TRANSACTIONS_FILE, "r") as f:
            data = json.load(f)
        return [Transaction.from_dict(t) for t in data]
    except Exception:
        return []

def save_transaction(transaction):
    transactions = load_transactions()
    transactions.append(transaction)
    with open(TRANSACTIONS_FILE, "w") as f:
        json.dump([t.to_dict() for t in transactions], f, indent=4)

def register(accounts):
    from datetime import datetime
    import uuid
    name = input("F.I.Sh: ")
    account_number = input("Account number: ")
    balance = int(input("Starting balance: "))
    acc_id = str(uuid.uuid4())
    created_at = datetime.now()
    acc = BankAccount(acc_id, name, account_number, balance, created_at)
    accounts.append(acc)
    save_accounts(accounts)
    print("Registered successfully!")
    return acc

def login(accounts):
    account_number = input("Account number: ")
    for acc in accounts:
        if acc.account_number == account_number:
            print(f"Welcome {acc.name}!")
            return acc
    print("Account not found!")
    return None

def deposit(account, amount):
    from datetime import datetime
    import uuid
    t = Transaction(str(uuid.uuid4()), "deposit", "bank", account.name, amount, "pending", datetime.now())
    if amount > 0:
        account.balance += amount
        t.status = "success"
    else:
        t.status = "failed"
    account.transactions.append(t)
    save_transaction(t)
    print(f"Deposited {amount}. Current balance: {account.balance}")
    return t

def withdraw(account, amount):
    from datetime import datetime
    import uuid
    t = Transaction(str(uuid.uuid4()), "withdraw", account.name, "bank", amount, "pending", datetime.now())
    if 0 < amount <= account.balance:
        account.balance -= amount
        t.status = "success"
    else:
        t.status = "failed"
    account.transactions.append(t)
    save_transaction(t)
    print(f"Withdrew {amount}. Current balance: {account.balance}")
    return t
