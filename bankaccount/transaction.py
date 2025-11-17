class Transaction:
    def __init__(self, id, type, sender, receiver, amount, status, date):
        self.id = id
        self.type = type
        self.sender = sender
        self.receiver = receiver
        self.amount = amount
        self.status = status
        self.date = date

    def to_dict(self):
        return {
            "id": self.id,
            "type": self.type,
            "sender": self.sender,
            "receiver": self.receiver,
            "amount": self.amount,
            "status": self.status,
            "date": self.date.isoformat() if hasattr(self.date, "isoformat") else self.date
        }

    @staticmethod
    def from_dict(data):
        from datetime import datetime
        dt = data["date"]
        if isinstance(dt, str):
            dt = datetime.fromisoformat(dt)
        return Transaction(data["id"], data["type"], data["sender"], data["receiver"], data["amount"], data["status"], dt)

    def __str__(self):
        return f"{self.sender} -> {self.receiver}: {self.amount} [{self.status}] at {self.date}"
