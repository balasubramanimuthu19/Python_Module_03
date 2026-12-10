
# Banking Management System
# Create Bank Account

class BankAccount:

    def __init__(self, name, account_number, balance):
        self.name = name
        self.account_number = account_number
        self.balance = balance

    def display_details(self):
        print("Account Holder:", self.name)
        print("Account Number:", self.account_number)
        print("Balance: Rs.", self.balance)


# Create account
name = input("Enter account holder name: ")
account_number = input("Enter account number: ")
balance = float(input("Enter initial deposit: "))

account1 = BankAccount(name, account_number, balance)

print("\nAccount created successfully!")
account1.display_details()
