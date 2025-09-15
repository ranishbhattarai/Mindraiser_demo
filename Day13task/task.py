def register():
    username = input("Enter new username:")
    password = input("Enter new password:")
    format={username:{password, usertype}}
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


ask_user = input("Do you want to Login or Register? (L/R): ")
if ask_user.lower() == 'r':
    register()
elif ask_user.lower() == 'l':
    username = login()
    if username:
        main_session(username)