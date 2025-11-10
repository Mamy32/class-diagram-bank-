from customer import Customer

class Bank:
    def __init__(self,bName):
        self.bank_name = bName
        self.customers = []
        self.numberOfCustomer = 0

    def bankName(self,bankName):
        self.bank_name = bankName

    def addCustomers(self,f,l):
        newCustomers = Customer(f,l)
        self.customers.append(newCustomers)
        self.numberOfCustomer +=1

    def getNumOfCustomer(self) -> int:
        return self.numberOfCustomer

    def getCustomer(self,index) -> Customer:
        return self.customers[index]

    def getBankName(self):
        return self.bank_name



