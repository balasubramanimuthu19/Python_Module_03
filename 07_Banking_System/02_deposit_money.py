
# Banking Management System
# Deposit Money

class BankAccount:

    def __init__(self, name, account_number, balance):
        self.name = name
        self.account_number = account_number
        self.balance = balance

    # Deposit money
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Amount deposited successfully!")
        else:
            print("Invalid deposit amount!")

    # Display balance
    def display_balance(self):
        print("Account Holder:", self.name)
        print("Account Number:", self.account_number)
        print("Available Balance:", self.balance)


# Create account
account1 = BankAccount("Balasubramani", "1001", 5000)

# Display original balance
account1.display_balance()

print("----------------------")

# Deposit amount
account1.deposit(2000)

# Display updated balance
account1.display_balance()
