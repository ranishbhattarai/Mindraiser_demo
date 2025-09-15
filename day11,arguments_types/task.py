# todo: Accounting : Function based
# create dictionary with username as key and password as value
# create dictionary with username as key and balance as value
# get the username and password from user
# check if the credentials provided by user is correct or not. If Yes print Login success if no Print a statement
# if login successfully, show options 1. show detail, 2. add balance
# if user choice is 1. the print the detail of the user (username, balance)
# if user choice is 2. get the amount to add, the add the balance and amount, the print the sum
# handle the exception
# implement loop
user_dict={
    "user1": "pass1",
    "user2": "pass2",
    "user3": "pass3",  
    "user4": "pass4",
    "user5": "pass5",
    "user6": "pass6"
}
balance_dict={
    "user1": 1000,
    "user2": 2000,
    "user3": 3000,
    "user4": 4000,
    "user5": 5000,
    "user6": 6000
}
input_1 = input("Enter your username: ")
input_2 = input("Enter your password: ")

def login(username, password):
    if user_dict.get(username)==password:
        print("Login Successful")
        return True
    else:
        print("Login Failed")
        return False
def show_details(username):
    print(f"Username:{username}")
    print(f"Balance: {balance_dict.get(username)}")

if login(input_1, input_2):
    while True:
        print("1. Show Details")
        print("2. Add Balance")
        print("3. Exit")
        choice = input("Enter your choice: ")
        if choice == '1':
            show_details(input_1)
        elif choice == '2':
            try:
                amount = float(input("Enter amount to add: "))
                balance_dict[input_1] += amount
                print(f"New Balance: {balance_dict[input_1]}")
            except ValueError:
                print("Invalid amount. Please enter a number.")
        elif choice == '3':
            print("Exiting...")
            break
        else:
            print("Invalid choice")
