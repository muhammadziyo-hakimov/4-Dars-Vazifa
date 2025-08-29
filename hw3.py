class Animal:
    def __init__(self, age, typ):
        self.age = age
        self.typ = typ

    
class Bird(Animal):
    def __init__(self, name, age, typ):
        self.name = name
        super().__init__(age, typ)
        
    def fly(self):
        print(f"{self.typ} uchyabti")

class Fish(Animal):
    def __init__(self, name, age, typ):
        self.name = name
        super().__init__(age, typ)

    def swim(self):
        print(f"{self.typ} suzyapti")

b1 = Bird("Ali", 5, "Popugay")
f1 = Fish('Vali', 3, "Masqaraboz baliq")

b1.fly()
f1.swim()

