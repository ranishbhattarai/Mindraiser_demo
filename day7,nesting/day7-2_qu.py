# get the age of user:
# if the age is greater or equal to 18 ask if the user has driving license
# if yes print(Great or any other statement) and if no print(any statement)
# if the age is less than 18, ask user if they want driving license
# if yes print any statement, if no print any statement

age=int(input("Enter your age: "))
if age>=18:
    has_license=input("Do you have driving license?(yes/no): ")
    if has_license.lower()=="yes":
        print("Great! You can Drive")
    else:
        print("you cannot Drive")
elif age<18:
    want_license=input("Do you want driving license? (yes/no): ")
    if want_license.lower()=="yes":
        print("You can apply for a driving license when you turn 18.")
    else:
        print("Thankyou")
