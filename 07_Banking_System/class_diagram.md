
# Banking Management System - Class Diagram

```mermaid
classDiagram
    class BankAccount {
        -name
        -account_number
        -__balance
        -transactions
        +display_details()
        +deposit(amount)
        +withdraw(amount)
        +check_balance()
        +display_history()
    }

    class BankingSystem {
        +accounts
        +create_account()
        +search_account()
        +main_menu()
    }

    BankingSystem "1" --> "*" BankAccount : manages
```
