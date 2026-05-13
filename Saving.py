from Account import Account

class Savings(Account):

    def __init__(self, owner, balance=0):
        super().__init__(owner, balance)

        self.interest_rate = 0.02
        self.withdraw_limit = 100

       Override withdraw method
    def withdraw(self, amount):

        if amount > self.withdraw_limit:
            print("Cannot withdraw more than $100")

        elif amount > self.balance:
            print("Insufficient balance")

        else:
            self.balance -= amount
            print("Withdrawal successful")

     Apply interest
    def apply_interest(self):
        interest = self.balance * self.interest_rate
        self.deposit(interest)

        print("Interest added")
        print("New balance:", self.get_balance())
