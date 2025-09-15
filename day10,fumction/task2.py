#implementation exception in calculator also add function
while True:
    def add(num1, num2):
        return num1 + num2
    def subtract(num1, num2):
        return num1 - num2
    def multiply(num1, num2):
        return num1 * num2
    def divide(num1, num2):
        return num1 / num2

    try:
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter second number: "))
        operation = input("Enter operation (+, -, *, /): ")
        
        if operation == '+':
            add(num1,num2)
        elif operation == '-':
            subtract(num1,num2)
        elif operation == '*':
            multiply(num1,num2)
        elif operation == '/':
            divide(num1,num2)
        else:
            print("Invalid operation. Please enter +, -, *, or /.")
            continue
    except ValueError:
        print("Invalid input. Please enter a valid number.")
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
    
    continue_calculating = input("Do you want to continue calculating? (yes/no): ")
    if continue_calculating.lower() == "no":
        break



