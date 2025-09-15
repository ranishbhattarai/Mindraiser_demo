# create a dictionary of username and password where username is key and password is value
# get username and password form user
# check if the username exist in the dictionary and check if the entered password is correct: 
   # if the credentials are correct print out a statement
   # if the credential are not correct print out a statement

# user_dictionary={
#     "ranish":"password1",
#     "nishan":"password2",
#     "kamal":"password3",
#     "ram":"password4"
# }
# username=input("enter the username: ")


# if username in user_dictionary:
#     password=input("enter the password: ")
#     if user_dictionary[username]==password:
#         print("login")
#     else:
#         print("invalid password")
# else:
#     print("invalid username")

username = ["ram","shyam","hari"]
name = input("Enter your username: ")
for i in username:
   if i == name:
      print("Login successful.")
      break
else:
   print("Invalid username")