
# =====================================
# PYTHON BANKING MANAGEMENT SYSTEM
# =====================================

class BankAccount:

    def __init__(self, name, account_number, balance):
        self.name = name
        self.account_number = account_number
        self.__balance = balance
        self.transactions = []

    # 1. Account Details
    def display_details(self):
        print("\n----- ACCOUNT DETAILS -----")
        print("Account Holder:", self.name)
        print("Account Number:", self.account_number)
        print("Balance: Rs.", self.__balance)

    # 2. Deposit Money
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.transactions.append("Deposited: Rs." + str(amount))
            print("Deposit successful!")
        else:
            print("Invalid deposit amount!")

    # 3. Withdraw Money
    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            self.transactions.append("Withdrawn: Rs." + str(amount))
            print("Withdrawal successful!")
        elif amount <= 0:
            print("Invalid withdrawal amount!")
        else:
            print("Insufficient balance!")

    # 4. Check Balance
    def check_balance(self):
        print("Available Balance: Rs.", self.__balance)

    # 5. Transaction History
    def display_history(self):
        print("\n----- TRANSACTION HISTORY -----")

        if len(self.transactions) == 0:
            print("No transactions found.")
        else:
            for transaction in self.transactions:
                print(transaction)

        self.check_balance()


# Store multiple accounts
accounts = {}


# 6. Create Account
def create_account():
    print("\n----- CREATE ACCOUNT -----")

    account_number = input("Enter account number: ")

    if account_number in accounts:
        print("Account number already exists!")
        return

    name = input("Enter account holder name: ")
    balance = float(input("Enter initial balance: Rs."))

    if balance < 0:
        print("Invalid initial balance!")
        return

    account = BankAccount(name, account_number, balance)
    accounts[account_number] = account

    print("Account created successfully!")


# 7. Search Account
def search_account():
    number = input("Enter account number: ")

    if number in accounts:
        print("Account found!")
        accounts[number].display_details()
    else:
        print("Account not found!")


# Main Banking Menu
while True:

    print("\n===== BANKING MANAGEMENT SYSTEM =====")
    print("1. Create Account")
    print("2. Account Details")
    print("3. Deposit Money")
    print("4. Withdraw Money")
    print("5. Check Balance")
    print("6. Transaction History")
    print("7. Search Account")
    print("8. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        create_account()

    elif choice == "2":
        number = input("Enter account number: ")

        if number in accounts:
            accounts[number].display_details()
        else:
            print("Account not found!")

    elif choice == "3":
        number = input("Enter account number: ")

        if number in accounts:
            amount = float(input("Enter deposit amount: Rs."))
            accounts[number].deposit(amount)
        else:
            print("Account not found!")

    elif choice == "4":
        number = input("Enter account number: ")

        if number in accounts:
            amount = float(input("Enter withdrawal amount: Rs."))
            accounts[number].withdraw(amount)
        else:
            print("Account not found!")

    elif choice == "5":
        number = input("Enter account number: ")

        if number in accounts:
            accounts[number].check_balance()
        else:
            print("Account not found!")

    elif choice == "6":
        number = input("Enter account number: ")

        if number in accounts:
            accounts[number].display_history()
        else:
            print("Account not found!")

    elif choice == "7":
        search_account()

    elif choice == "8":
        print("Thank you for using our Banking System!")
        break

    else:
        print("Invalid choice! Please try again.")
