# Name: Aman kumar
# Roll Number: 11751
# Unit: 3
# Question Number: 3.1

from decimal import Decimal, InvalidOperation


class BankAccount:
    total_accounts = 0
    interest_rate = Decimal("4")

    @staticmethod
    def valid_number(number):
        return len(number) == 6 and number.isdecimal()

    @classmethod
    def update_rate(cls, rate):
        if not rate.is_finite() or rate < 0:
            raise ValueError("Invalid rate")
        cls.interest_rate = rate

    def __init__(self, number):
        if not self.valid_number(number):
            raise ValueError("Use six digits")
        self._number = number
        self.__balance = Decimal("0")
        self.history = []
        BankAccount.total_accounts += 1

    def deposit(self, amount):
        if not amount.is_finite() or amount <= 0:
            raise ValueError("Enter a positive amount")
        self.__balance += amount
        self.history.append(f"Deposit {amount}")

    def withdraw(self, amount):
        if not amount.is_finite() or not 0 < amount <= self.__balance:
            raise ValueError("Invalid amount or insufficient funds")
        self.__balance -= amount
        self.history.append(f"Withdrawal {amount}")

    def transfer(self, other, amount):
        if other is self:
            raise ValueError("Select a different account")
        self.withdraw(amount)
        other.deposit(amount)
        self.history[-1] += f" to {other._number}"
        other.history[-1] += f" from {self._number}"

    def statement(self):
        print(*self.history, sep="\n")
        print(f"Balance: {self.__balance:.2f}")


accounts = {}
while True:
    print("Accounts:", BankAccount.total_accounts, "Interest (%):", BankAccount.interest_rate)
    option = input("1 Open  2 Deposit  3 Withdraw  4 Transfer  5 Statement  6 Set rate  0 Exit: ")
    try:
        if option == "0":
            break
        if option == "6":
            BankAccount.update_rate(Decimal(input("Rate (%): ")))
            continue
        if option not in ("1", "2", "3", "4", "5"):
            raise ValueError("Invalid choice")
        number = input("Account number: ")
        if option == "1":
            if number in accounts:
                raise ValueError("Account already exists")
            accounts[number] = BankAccount(number)
            continue
        account = accounts[number]
        if option == "5":
            account.statement()
            continue
        amount = Decimal(input("Amount: "))
        if option == "2":
            account.deposit(amount)
        elif option == "3":
            account.withdraw(amount)
        else:
            account.transfer(accounts[input("Recipient: ")], amount)
    except KeyError:
        print("Account not found")
    except (ValueError, InvalidOperation) as error:
        print("Invalid request:", error)
