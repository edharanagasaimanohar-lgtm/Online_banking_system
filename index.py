from abc import ABC, abstractmethod
from datetime import datetime


# ---------------------- TRANSACTION CLASS ----------------------
class Transaction:
    def __init__(self, t_type, amount):
        self.t_type = t_type
        self.amount = amount
        self.date = datetime.now()

    def __str__(self):
        return f"{self.t_type} | {self.amount} | {self.date.strftime('%Y-%m-%d %H:%M:%S')}"


# ---------------------- ABSTRACT ACCOUNT CLASS ----------------------
class Account(ABC):
    def __init__(self, acc_no, name, pin, balance=0):
        self._acc_no = acc_no
        self._name = name
        self._pin = pin
        self._balance = balance
        self._transactions = []
        self._is_blocked = False

    def check_pin(self, pin):
        return self._pin == pin

    def deposit(self, amount):
        if self._is_blocked:
            print("Account is blocked!")
            return

        if amount > 0:
            self._balance += amount
            self._transactions.append(Transaction("Deposit", amount))
            print("Deposit successful!")
        else:
            print("Invalid amount!")

    def withdraw(self, amount):
        if self._is_blocked:
            print("Account is blocked!")
            return

        if amount <= 0:
            print("Invalid amount!")
        elif amount > self._balance:
            print("Insufficient balance!")
        else:
            self._balance -= amount
            self._transactions.append(Transaction("Withdraw", amount))
            print("Withdrawal successful!")

    def get_balance(self):
        return self._balance

    def show_transactions(self):
        if not self._transactions:
            print("No transactions yet.")
        for t in self._transactions:
            print(t)

    def block_account(self):
        self._is_blocked = True

    @abstractmethod
    def calculate_interest(self):
        pass


# ---------------------- SAVINGS ACCOUNT ----------------------
class SavingsAccount(Account):
    def calculate_interest(self):
        return self._balance * 0.04


# ---------------------- CURRENT ACCOUNT ----------------------
class CurrentAccount(Account):
    def calculate_interest(self):
        return self._balance * 0.02


# ---------------------- BANK CLASS ----------------------
class Bank:
    def __init__(self):
        self.accounts = {}

    def create_account(self):
        acc_no = input("Enter Account Number: ")
        name = input("Enter Name: ")
        pin = input("Set 4-digit PIN: ")
        acc_type = input("Account Type (savings/current): ").lower()

        if acc_type == "savings":
            account = SavingsAccount(acc_no, name, pin)
        else:
            account = CurrentAccount(acc_no, name, pin)

        self.accounts[acc_no] = account
        print("Account created successfully!")

    def login(self):
        acc_no = input("Enter Account Number: ")
        pin = input("Enter PIN: ")

        account = self.accounts.get(acc_no)

        if account and account.check_pin(pin):
            print("Login successful!")
            return account
        else:
            print("Invalid credentials!")
            return None

    def transfer(self, sender):
        receiver_acc_no = input("Enter Receiver Account Number: ")
        amount = float(input("Enter Amount to Transfer: "))

        receiver = self.accounts.get(receiver_acc_no)

        if not receiver:
            print("Receiver not found!")
            return

        if amount > sender.get_balance():
            print("Insufficient balance!")
            return

        sender.withdraw(amount)
        receiver.deposit(amount)
        print("Transfer successful!")

    def admin_view_all(self):
        for acc_no, acc in self.accounts.items():
            print(f"Account: {acc_no}, Name: {acc._name}, Balance: {acc.get_balance()}")


# ---------------------- MAIN APP ----------------------
def main():
    bank = Bank()

    while True:
        print("\n--- ONLINE BANKING SYSTEM ---")
        print("1. Create Account")
        print("2. Login")
        print("3. Admin View All Accounts")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            bank.create_account()

        elif choice == "2":
            user = bank.login()
            if user:
                while True:
                    print("\n--- ACCOUNT MENU ---")
                    print("1. Deposit")
                    print("2. Withdraw")
                    print("3. Check Balance")
                    print("4. Transfer")
                    print("5. View Transactions")
                    print("6. Calculate Interest")
                    print("7. Logout")

                    option = input("Enter option: ")

                    if option == "1":
                        amt = float(input("Enter amount: "))
                        user.deposit(amt)

                    elif option == "2":
                        amt = float(input("Enter amount: "))
                        user.withdraw(amt)

                    elif option == "3":
                        print("Balance:", user.get_balance())

                    elif option == "4":
                        bank.transfer(user)

                    elif option == "5":
                        user.show_transactions()

                    elif option == "6":
                        print("Interest:", user.calculate_interest())

                    elif option == "7":
                        break

                    else:
                        print("Invalid option!")

        elif choice == "3":
            bank.admin_view_all()

        elif choice == "4":
            print("Thank you for using our bank!")
            break

        else:
            print("Invalid choice!")


main()