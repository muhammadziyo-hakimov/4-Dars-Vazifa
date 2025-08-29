class BankAcc:
    def  __init__(self, number, id, balance):
        self.number = number
        self.id = id
        self.__bal = balance

    @property
    def bal(self):
        return self.__bal
    
    def deposit(self, a):
        self.__bal += a
    
    def withdraw(self, a):
        self.__bal -= a


    


    

b1 = BankAcc(49008, 103, 340000)
print(b1.bal)


b1.deposit(350000)
print(b1.bal)

b1.withdraw(90000)
print(b1.bal)




        