from abc import ABC, abstractmethod

class Employee(ABC):

    def __init__(self, name):
        self.name = name

    @abstractmethod
    def calculate_salary(self):
        pass

    def display(self):
        print("Employee Name:", self.name)


class FullTimeEmployee(Employee):
    def calculate_salary(self):
        print("Salary: 30000")


class PartTimeEmployee(Employee):
    def calculate_salary(self):
        print("Salary: 15000")


class Intern(Employee):
    def calculate_salary(self):
        print("Salary: 5000")


obj1 = FullTimeEmployee("Ravi")
obj1.display()
obj1.calculate_salary()

obj2 = PartTimeEmployee("Kiran")
obj2.display()
obj2.calculate_salary()

obj3 = Intern("Ram")
obj3.display()
obj3.calculate_salary()