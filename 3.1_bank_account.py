# Name: Ravi SHarma
# Roll Number: RU-25-11147
# Unit: Unit 3
# Question Number: 3.1

class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, owner, acc_no, balance=0.0, overdraft=500.0):
        if not BankAccount.validate_account(acc_no):
            raise ValueError("Account number must be 6-12 alphanumeric chars.")
        self.owner = owner
        self._acc_no = acc_no.upper()
        self.__balance = float(balance)
        self.overdraft = float(overdraft)
        self.transactions = [f"Opened: {self.__balance:.2f}"]
        BankAccount.total_accounts += 1

    @classmethod
    def update_rate(cls, rate):
        cls.interest_rate = float(rate)

    @staticmethod
    def validate_account(acc_no):
        acc_no = acc_no.strip()
        return acc_no.isalnum() and 6 <= len(acc_no) <= 12

    def deposit(self, amt):
        if amt <= 0:
            raise ValueError("Amount must be positive.")
        self.__balance += amt
        self.transactions.append(f"Deposit +{amt:.2f} -> {self.__balance:.2f}")

    def withdraw(self, amt):
        if amt <= 0 or self.__balance - amt < -self.overdraft:
            raise ValueError("Invalid amount or overdraft limit exceeded.")
        self.__balance -= amt
        self.transactions.append(f"Withdraw -{amt:.2f} -> {self.__balance:.2f}")

    def transfer(self, target, amt):
        self.withdraw(amt)
        target.deposit(amt)

    def info(self):
        print(f"{self._acc_no} | {self.owner} | Bal: {self.__balance:.2f} | Rate: {BankAccount.interest_rate*100:.1f}%")


accounts = {
    "ACC101": BankAccount("Aarav", "ACC101", 4000),
    "ACC102": BankAccount("Diya", "ACC102", 2000),
}

while True:
    print("\n1. List  2. Deposit  3. Withdraw  4. Transfer  5. Rate  6. History  7. Exit")
    ch = input("Choice: ").strip()
    try:
        if ch == "1":
            print("Total accounts:", BankAccount.total_accounts)
            for a in accounts.values():
                a.info()
        elif ch == "2":
            accounts[input("Acc: ").upper()].deposit(float(input("Amount: ")))
        elif ch == "3":
            accounts[input("Acc: ").upper()].withdraw(float(input("Amount: ")))
        elif ch == "4":
            accounts[input("From: ").upper()].transfer(accounts[input("To: ").upper()], float(input("Amount: ")))
        elif ch == "5":
            BankAccount.update_rate(float(input("Rate (e.g. 0.05): ")))
        elif ch == "6":
            print(accounts[input("Acc: ").upper()].transactions)
        elif ch == "7":
            break
    except Exception as e:
        print("Error:", e)
