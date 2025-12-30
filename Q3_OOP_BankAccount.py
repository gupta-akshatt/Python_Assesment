class BankAccount:
    def __init__(self, account_number, name, balance=0):
        self.account_number = account_number
        self.name = name
        self.balance = balance
    
    def deposit(self, amount):
        self.balance += amount
        print("Deposited", amount)
        # print("Amount after depositing", self.balance)
        # print()
    
    def withdraw(self, amount):
        if amount > self.balance:
            print("Not enough")      # if not enough amount

        else:
            self.balance -= amount
            print("Withdraw", amount)
            # print("Final Amount", self.balance)
            # print()

    def get_balance(self):
        print("Balance", self.balance)
        print()

acc=BankAccount(123, "XYZ", 10000)
acc.deposit(5000)
acc.withdraw(4000)
acc.get_balance()

acc2=BankAccount(456, "RAM", 20000)
acc2.withdraw(30000) 
acc2.get_balance()