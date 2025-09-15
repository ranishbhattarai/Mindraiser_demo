# Create a password checker that asks the user for a password and checks if it meets these criteria:
# At least 8 characters
# Contains both letters and numbers
# Contains at least one special character

password=str(input("Enter your password: "))
if len(password)>=8:
    if any(char.isdigit() for char in password):
        if any(not char.isalnum() for char in password):
            print("Strong password")
        else:
            print("Weak password:Password must contain at least one special character")
    else:
        print("Weak password:Password must contain at least one number")
else:
    print("Weak password:Password must be at least 8 characters long")
