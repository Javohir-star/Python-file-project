class BankAccount:
    def __init__(self, id, name, account_number, balance=0, created_at=None):
        self.id = id
        self.name = name
        self.account_number = account_number
        self.balance = balance
        self.created_at = created_at
        self.transactions = []

    def deposit(self, amount):
        from bankaccount.transaction import Transaction
        from datetime import datetime
        import uuid
        t = Transaction(str(uuid.uuid4()), "deposit", "bank", self.name, amount, "pending", datetime.now())
        if amount > 0:
            self.balance += amount
            t.status = "success"
        else:
            t.status = "failed"
        self.transactions.append(t)
        return t

    def withdraw(self, amount):
        from bankaccount.transaction import Transaction
        from datetime import datetime
        import uuid
        t = Transaction(str(uuid.uuid4()), "withdraw", self.name, "bank", amount, "pending", datetime.now())
        if 0 < amount <= self.balance:
            self.balance -= amount
            t.status = "success"
        else:
            t.status = "failed"
        self.transactions.append(t)
        return t

    def to_dict(self):
        return {
            "id": str(self.id),
            "name": self.name,
            "account_number": self.account_number,
            "balance": self.balance,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "transactions": [t.to_dict() for t in self.transactions]
        }

    @staticmethod
    def from_dict(data, TransactionClass):
        acc = BankAccount(
            id=data["id"],
            name=data["name"],
            account_number=data["account_number"],
            balance=data.get("balance", 0),
            created_at=None
        )
        from datetime import datetime
        if data.get("created_at"):
            acc.created_at = datetime.fromisoformat(data["created_at"])
        for tdata in data.get("transactions", []):
            acc.transactions.append(TransactionClass.from_dict(tdata))
        return acc
