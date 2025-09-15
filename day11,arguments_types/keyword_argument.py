#keyword_argument: This allows you to pass arguments to a function by 
# explicitly specifying the parameter name, making the code more readable and flexible.
def calculate_area(length, width):
    print(f"The area of the rectangle is: {length * width}")

# Calling the function with keyword arguments
calculate_area(width=5, length=10)