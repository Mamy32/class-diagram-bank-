from account import Account
from bank import Bank

bank = Bank("My Bank")

# Add customers
bank.addCustomers("Alice", "Smith")
bank.addCustomers("Bob", "Brown")

print("Bank name:", bank.getBankName())
print("Number of customers:", bank.getNumOfCustomer())  # 2

# Give Alice an account
alice = bank.getCustomer(0)
alice_account = Account(300.0)
alice.set_account(alice_account)

print(alice.get_firstName(), alice.get_lastName())
print("Alice balance:", alice.get_account().get_balance())

# Deposit and withdraw
alice.get_account().deposit(50)
print("After deposit:", alice.get_account().get_balance())  # 350.0

alice.get_account().withdraw(100)
print("After withdraw:", alice.get_account().get_balance()) # 250.0
