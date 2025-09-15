while True:
    num1=int(input("Enter first number: "))
    num2=int(input("Enter second number: "))
    operation=input("Enter operation (+, -, *, /): ")
    if operation=='+' :
        result=num1+num2
    elif operation=='-':
        result=num1-num2
    elif operation=='*':
        result=num1*num2
    elif operation=='/':
        result=num1/num2
    print("The result is:", result)
    continue_calculating = input("Do you want to continue calculating? (yes/no): ")
    if continue_calculating.lower() == "no":
        break



