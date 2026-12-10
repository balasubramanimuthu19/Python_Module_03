
# Banking Management System
# Search Bank Account

class BankAccount:

    def __init__(self, name, account_number, balance):
        self.name = name
        self.account_number = account_number
        self.balance = balance

    def display_details(self):
        print("\n----- ACCOUNT DETAILS -----")
        print("Name:", self.name)
        print("Account Number:", self.account_number)
        print("Balance: Rs.", self.balance)


# Store accounts
accounts = {}

account1 = BankAccount("Balasubramani", "1001", 5000)
account2 = BankAccount("Justin", "1002", 8000)

accounts["1001"] = account1
accounts["1002"] = account2

# Search account
search_number = input("Enter account number to search: ")

if search_number in accounts:
    print("Account found!")
    accounts[search_number].display_details()
else:
    print("Account not found!")
