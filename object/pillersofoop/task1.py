# Banking System
# create class Account : Private attribute- owner,acc_number,balance. : Method: deposit, get_balance
# create Saving account class that inherits Account class : method withdraw - allow withdraw if balance is sufficient
# create GeneralAccount class that inherits Acount class: method withdraw - allow withdraw if balance is sufficient

# create multiple objects

class Account:
    def __init__(self, owner, acc_number, balance=0):
        self.__owner = owner
        self.__acc_number = acc_number
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited: {amount}. New balance: {self.__balance}")
        else:
            print("Deposit amount must be positive.")

    def get_balance(self):
        return self.__balance

class SavingAccount(Account):
    def withdraw(self, amount):
        if amount > 0 and amount <= self.get_balance():
            new_balance = self.get_balance() - amount
            print(f"Withdrew: {amount}. New balance: {new_balance}")
        else:
            print("Insufficient balance or invalid amount.")

# class GeneralAccount(Account):
#     def withdraw(self, amount):
#         if amount > 0 and amount <= self.get_balance():
#             new_balance = self.get_balance() - amount
#             print(f"Withdrew: {amount}. New balance: {new_balance}")
#         else:
#             print("Insufficient balance or invalid amount.")

savings = SavingAccount("RANISH", "RA123", 1000)
# general = GeneralAccount("RANISH", "GA123", 500)
savings.deposit(500)
savings.withdraw(300)