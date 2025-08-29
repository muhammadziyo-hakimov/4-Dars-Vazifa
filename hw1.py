class Employee:
    def __init__(self, name, level, salary):
        self.name = name
        self.level = level
        self.salary = salary

    def work(self):
        print("Working...")

    

class Manager(Employee):
    def __init__(self, name, level, salary, num_emps):
        self.num_eps = num_emps
        super().__init__(name, level, salary)

    def call_employers(self):
        print('Calling an employee...')


class Developer(Employee):
    def __init__(self, name, level, salary, dev_lang):
        self.dev_lang = dev_lang
        super().__init__(name, level, salary)

    def coding(self):
        print('Coding...')


man = Manager("Ali","Manager", 350000, 20)
dev = Developer("Vali", "Developer", 4500000, "Python")

man.work()
man.call_employers()
dev.work()
dev.coding()