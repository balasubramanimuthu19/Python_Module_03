
# Banking Management System
# Display Account Details

class BankAccount:

    def __init__(self, name, account_number, balance):
        self.name = name
        self.account_number = account_number
        self.balance = balance

    # Display account details
    def display_details(self):
        print("\n===== ACCOUNT DETAILS =====")
        print("Account Holder:", self.name)
        print("Account Number:", self.account_number)
        print("Available Balance: Rs.", self.balance)


# Create sample account
account1 = BankAccount("Balasubramani", "1001", 5000)

# Display details
account1.display_details()

