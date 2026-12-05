from abc import ABC, abstractmethod

class FoodOrder(ABC):

    @abstractmethod
    def place_order(self):
        pass

    def order_status(self):
        print("Order is being processed")


class PizzaOrder(FoodOrder):
    def place_order(self):
        print("Pizza order placed")


class BurgerOrder(FoodOrder):
    def place_order(self):
        print("Burger order placed")


class BiryaniOrder(FoodOrder):
    def place_order(self):
        print("Biryani order placed")


obj1 = PizzaOrder()
obj1.place_order()
obj1.order_status()

obj2 = BurgerOrder()
obj2.place_order()
obj2.order_status()

obj3 = BiryaniOrder()
obj3.place_order()
obj3.order_status()