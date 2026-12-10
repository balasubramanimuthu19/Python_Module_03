
# Banking Management System
# Withdraw Money

class BankAccount:

    def __init__(self, name, account_number, balance):
        self.name = name
        self.account_number = account_number
        self.balance = balance

    # Withdraw money
    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            print("Withdrawal successful!")
        elif amount <= 0:
            print("Invalid withdrawal amount!")
        else:
            print("Insufficient balance!")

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

# Withdraw amount
account1.withdraw(1500)

# Display updated balance
account1.display_balance()
