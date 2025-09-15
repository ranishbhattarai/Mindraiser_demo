# create a dictionary of username and password where username is key and password is value
username = {"ram":"123","shyam":"shyam123"}
# get username and password form user
# check if the username exist in the dictionary and check if the entered password is correct: 
   # if the credentials are correct print out a statement
   # if the credential are not correct print out a statement
name=input("Enter your username: ")
if name in username:
    password=input("Enter your password: ")
    if username[name]==password:
        print("Login successful.")
    else:
        print("Invalid password.")
else:
    print("Invalid username.")
