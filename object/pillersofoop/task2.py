#create a class Bank: (Attributes: Account_number, Balance (should not be directly accessible)), (Method: display the details of the account)
# create some objects

class Bank:
    def __init__(self, account_number, balance=0):
        self.__account_number = account_number
        self.__balance = balance

    def display_account_details(self):
        print(f"Account Number: {self.__account_number}")
        print(f"Balance: {self.__balance}")

b1 = Bank("123456789", 1000)
b2 = Bank("987654321", 2500)
b3 = Bank("555555555", 500)

b1.display_account_details()
b2.display_account_details()
b3.display_account_details()