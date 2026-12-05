from abc import ABC, abstractmethod

class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass

    def stop(self):
        print("Vehicle stopped")


class Car(Vehicle):
    def start(self):
        print("Car starts with a key")


class Bike(Vehicle):
    def start(self):
        print("Bike starts with a button")


class Bus(Vehicle):
    def start(self):
        print("Bus starts with a key")


obj1 = Car()
obj2 = Bike()
obj3 = Bus()

obj1.start()
obj1.stop()

obj2.start()
obj2.stop()

obj3.start()
obj3.stop()