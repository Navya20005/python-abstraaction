from abc import ABC, abstractmethod

class Bank(ABC):

    @abstractmethod
    def pay(self):
        pass


class UPI(Bank):
    def pay(self):
        print("Payment using UPI")


class CreditCard(Bank):
    def pay(self):
        print("Payment using Credit Card")


class NetBanking(Bank):
    def pay(self):
        print("Payment using Net Banking")


obj1 = UPI()
obj2 = CreditCard()
obj3 = NetBanking()

obj1.pay()
obj2.pay()
obj3.pay()