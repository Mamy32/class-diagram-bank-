from account import Account
class Customer:
    def __init__(self,f,l):
        self.firstName = f
        self.lastName = l
        self.account = None

    def get_firstName(self):
        return self.firstName

    def get_lastName(self):
        return self.lastName

    def get_account(self):
        return self.account

    def set_account(self, acct: Account):
        self.account = acct


