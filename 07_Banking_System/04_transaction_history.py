
# Banking Management System
# Transaction History

class BankAccount:

    def __init__(self, name, account_number, balance):
        self.name = name
        self.account_number = account_number
        self.balance = balance
        self.transactions = []

    # Deposit money
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.transactions.append("Deposited: Rs." + str(amount))
            print("Deposit successful!")
        else:
            print("Invalid amount!")

    # Withdraw money
    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            self.transactions.append("Withdrawn: Rs." + str(amount))
            print("Withdrawal successful!")
        else:
            print("Invalid amount or insufficient balance!")

    # Display transaction history
    def display_history(self):
        print("\nTransaction History:")

        if len(self.transactions) == 0:
            print("No transactions found.")
        else:
            for transaction in self.transactions:
                print(transaction)

        print("Available Balance:", self.balance)


# Create account
account1 = BankAccount("Balasubramani", "1001", 5000)

# Perform transactions
account1.deposit(2000)
account1.withdraw(1500)
account1.deposit(1000)

# Display history
account1.display_history()
