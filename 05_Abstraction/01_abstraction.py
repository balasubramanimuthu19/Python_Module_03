
from abc import ABC, abstractmethod

# Abstract class
class Bank(ABC):

    @abstractmethod
    def withdraw(self, amount):
        pass

    @abstractmethod
    def deposit(self, amount):
        pass


# Child class
class SBI(Bank):

    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            print("Withdrawal successful!")
        else:
            print("Insufficient balance or invalid amount!")

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Deposit successful!")
        else:
            print("Invalid amount!")

    def display_balance(self):
        print("Available Balance:", self.balance)


# Creating object
account = SBI(5000)

account.display_balance()

account.deposit(2000)
account.display_balance()

account.withdraw(1000)
account.display_balance()
