from abc import ABC, abstractmethod
import math

class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

    def display(self):
        print("Calculating Area")


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        print("Circle Area:", math.pi * self.radius ** 2)


class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        print("Rectangle Area:", self.length * self.width)


class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        print("Triangle Area:", 0.5 * self.base * self.height)


obj1 = Circle(5)
obj1.display()
obj1.area()

obj2 = Rectangle(10, 5)
obj2.display()
obj2.area()

obj3 = Triangle(10, 5)
obj3.display()
obj3.area()