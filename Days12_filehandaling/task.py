# todo:
# todo: Accounting : Function based
# ask user Login or Register:
# if Register: get username and password and store it in a file
# if login: get username and password and check if the credentials exists in the file
# If Yes print Login Sucess if no Print a statement
# if logined successfully, show options 1. show detail, 2. add balance
# if user choice is 1. the print the detail of the user (username, balance) 
# if user choice is 2. get the amount to add, the add the balance and amount, the print the sum and store it in a file
# handle the exception
# implement loop

def register():
    username = input("Enter new username:")
    password = input("Enter new password:")
    format={username:password}
    f=open("user_data.txt","a")
    f.write(str(format)+"\n")
    f.close()

def login():
    username = input("Enter username:")
    password = input("Enter password:")
    f=open("user_data.txt","r")
    data=f.readlines()
    f.close()
    for line in data:
        stored_data=eval(line.strip())
        if username in stored_data and stored_data[username]==password:
            print("Login Successful")
            return username
    print("Invalid credentials")
    return None


def main_session(username):
    balance_dict={}
    try:
        f=open("balance_data.txt","r")
        data=f.readlines()
        f.close()
        for line in data:
            stored_data=eval(line.strip())
            balance_dict.update(stored_data)
    except FileNotFoundError:
        pass

    if username not in balance_dict:
        balance_dict[username]=0

    while True:
        print("1. Show Details")
        print("2. Add Balance")
        print("3. Exit")
        choice = input("Enter your choice: ")
        if choice == '1':
            print(f"Username: {username}")
            print(f"Balance: {balance_dict[username]}")
        elif choice == '2':
            try:
                amount = float(input("Enter amount to add: "))
                balance_dict[username] += amount
                print(f"New Balance: {balance_dict[username]}")
                f=open("balance_data.txt","w")
                f.write(str({username:balance_dict[username]})+"\n")
                f.close()
            except ValueError:
                print("Invalid amount. Please enter a number.")
        elif choice == '3':
            print("Exiting...")
            break
        else:
            print("Invalid choice")




ask_user = input("Do you want to Login or Register? (L/R): ")
if ask_user.lower() == 'r':
    register()
elif ask_user.lower() == 'l':
    username = login()
    if username:
        main_session(username)
    
