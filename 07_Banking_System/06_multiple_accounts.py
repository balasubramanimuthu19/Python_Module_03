
# Banking Management System
# Multiple Bank Accounts

class BankAccount:

    def __init__(self, name, account_number, balance):
        self.name = name
        self.account_number = account_number
        self.balance = balance

    def display_details(self):
        print("Name:", self.name)
        print("Account Number:", self.account_number)
        print("Balance: Rs.", self.balance)


# Store multiple accounts using a dictionary
accounts = {}

# Create first account
account1 = BankAccount("Balasubramani", "1001", 5000)
accounts["1001"] = account1

# Create second account
account2 = BankAccount("Justin", "1002", 8000)
accounts["1002"] = account2

# Display all accounts
for account_number in accounts:
    print("\n-------------------")
    accounts[account_number].display_details()
