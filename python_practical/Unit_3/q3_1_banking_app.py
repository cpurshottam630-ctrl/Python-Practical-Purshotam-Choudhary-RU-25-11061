# Name: <Your Name>
# Roll Number: <Your Roll No>
# Unit: 3 | Question: 3.1 - Multi-Account Banking Application


class BankAccount:
    total_accounts = 0          # class variable
    interest_rate = 3.5         # class variable (percent)

    def __init__(self, account_number, holder, opening_balance=0.0):
        if not BankAccount.is_valid_account_number(account_number):
            raise ValueError("Account number must be exactly 8 digits.")
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self._account_number = account_number      # protected
        self.holder = holder
        self.__balance = float(opening_balance)    # private
        self._history = []
        BankAccount.total_accounts += 1
        self._log("OPEN", opening_balance)

    # ---- encapsulation ----
    @property
    def balance(self):
        return self.__balance

    @property
    def account_number(self):
        return self._account_number

    def _log(self, kind, amount):
        self._history.append((kind, amount, self.__balance))

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self.__balance += amount
        self._log("DEPOSIT", amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive.")
        if amount > self.__balance:                  # overdraft protection
            raise ValueError(f"Insufficient funds (balance {self.__balance:.2f}).")
        self.__balance -= amount
        self._log("WITHDRAW", amount)

    def transfer(self, target, amount):
        self.withdraw(amount)
        target.deposit(amount)
        self._history[-1] = ("TRANSFER-OUT", amount, self.__balance)
        target._history[-1] = ("TRANSFER-IN", amount, target.balance)

    def show_history(self):
        print(f"Transaction history for {self._account_number}:")
        for kind, amt, bal in self._history:
            print(f"  {kind:<13} {amt:>10.2f}   balance: {bal:>10.2f}")

    def __str__(self):
        return f"[{self._account_number}] {self.holder}: Rs. {self.__balance:.2f}"

    @classmethod
    def update_interest_rate(cls, new_rate):
        if new_rate < 0:
            raise ValueError("Rate cannot be negative.")
        cls.interest_rate = new_rate

    @staticmethod
    def is_valid_account_number(number):
        return isinstance(number, str) and number.isdigit() and len(number) == 8


accounts = {}


def find(prompt="Account number: "):
    num = input(prompt).strip()
    if num not in accounts:
        raise KeyError(f"No account {num}")
    return accounts[num]


def main():
    while True:
        print(f"\n=== Bank (accounts: {BankAccount.total_accounts}, "
              f"interest: {BankAccount.interest_rate}%) ===")
        print("1 Create  2 Deposit  3 Withdraw  4 Transfer  5 Show all  "
              "6 History  7 Set interest rate  0 Exit")
        c = input("Choose: ").strip()
        try:
            if c == "1":
                num = input("New 8-digit account number: ").strip()
                if num in accounts:
                    print("Account already exists.")
                    continue
                name = input("Holder name: ").strip()
                bal = float(input("Opening balance: "))
                accounts[num] = BankAccount(num, name, bal)
                print("Account created.")
            elif c == "2":
                acc = find()
                acc.deposit(float(input("Amount: ")))
                print(acc)
            elif c == "3":
                acc = find()
                acc.withdraw(float(input("Amount: ")))
                print(acc)
            elif c == "4":
                src = find("From account: ")
                dst = find("To account: ")
                src.transfer(dst, float(input("Amount: ")))
                print(src)
                print(dst)
            elif c == "5":
                for a in accounts.values():
                    print(a)
                if not accounts:
                    print("No accounts yet.")
            elif c == "6":
                find().show_history()
            elif c == "7":
                BankAccount.update_interest_rate(float(input("New rate %: ")))
            elif c == "0":
                break
            else:
                print("Invalid choice.")
        except (ValueError, KeyError) as e:
            print("Error:", e)


if __name__ == "__main__":
    main()
