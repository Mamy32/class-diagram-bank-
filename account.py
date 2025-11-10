class Account:
    def __init__(self, balance=10000):
        if balance < 0:
            self.balance = 0.0
        else:
            self.balance = float(balance)

    def get_balance(self) -> float:
        return self.balance

    def deposit(self, deposit_balance)-> bool:
        if deposit_balance <=0:
            return False

        self.balance += deposit_balance
        return True

    def withdraw(self, withdraw)->bool:
        if withdraw <=0 or withdraw > self.balance:
            return False

        self.balance -= withdraw
        return True

account  = Account()
print(F"{account.get_balance()} IDR")

account.deposit(10000)
print(F"{account.get_balance()} IDR")

account.withdraw(15000)
print(F"{account.get_balance()} IDR")





