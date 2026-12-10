
class BankAccount:

    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance

    def display(self):
        print("Account Holder:", self.name)
        print("Balance:", self.__balance)

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Amount deposited successfully!")
        else:
            print("Invalid amount!")

# Creating object
account1 = BankAccount("Balasubramani", 5000)

# Display account details
account1.display()

# Deposit money
account1.deposit(2000)

# Display updated balance
account1.display()
