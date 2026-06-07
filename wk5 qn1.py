class BankAccount:

    def __init__(self, name, account_number, balance=0):
        # it is used to store account details
        self.name = name
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
       # used to add money to account
        self.balance = self.balance + amount

    def withdraw(self, amount):
        # to check if balance is enough
        if amount > self.balance:
            print("Insufficient funds")
        else:
            self.balance = self.balance - amount

    def get_balance(self):
        # show current balance
        print(self.name, "-", self.balance)


# this is used create account objects
a1 = BankAccount("Ramesh Thapa", "A001", 5000)
a2 = BankAccount("Sunita Karki", "A002", 0)
a3 = BankAccount("Bikash Rai", "A003", 12000)

# to deposit money
a2.deposit(3000)

# try to withdraw more than balance
a3.withdraw(15000)

# for withdraw money
a1.withdraw(2000)

# to show final balances
a1.get_balance()
a2.get_balance()
a3.get_balance() 