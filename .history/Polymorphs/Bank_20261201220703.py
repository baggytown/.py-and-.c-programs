class BankAccount:
    def __init__(self, account_number: str, initial_balance: float = 0.0):
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative.")
        self.account_number = account_number
        self.balance = initial_balance

    def deposit(self, amount: float) -> bool:
        if amount <= 0:
            return False
        self.balance += amount
        return True

    def withdraw(self, amount: float) -> bool:
        if amount <= 0 or amount > self.balance:
            return False
        self.balance -= amount
        return True

    def get_balance(self) -> float:
        return self.balance


# Example usage
account = BankAccount("CA-8021-55901", 250.00)
account.deposit(100.00)
account.withdraw(50.00)
print(f"Account {account.account_number} balance: ${account.get_balance():.2f} CAD")
