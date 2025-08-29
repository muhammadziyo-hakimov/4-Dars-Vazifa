class Transport:
    def __init__(self, type, cap, year, mileage):
        self.type = type
        self.year = year
        self.cap = cap
        self.mileage = mileage

    def capacity(self):
        print(f"{self.type} ning sig'imi {self.cap} ta")


class Bus(Transport):
    def __init__(self, cap, year, mileage):
        super().__init__('Bus', cap, year, mileage)

    
class Train(Transport):
    def __init__(self, cap, year, mileage):
        super().__init__("Train", cap, year, mileage)

b1 = Bus(30, 2005, 34000)
tr1 = Train(200, 1999, 340000)

b1.capacity()
tr1.capacity()
        