class Account:

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

      Deposit money
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Deposit successful")
        else:
            print("Invalid amount")

       Withdraw money
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawal successful")
        else:
            print("Insufficient balance")

     Check balance
    def get_balance(self):
        return self.balance
