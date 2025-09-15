#exception handling: try, except, finally, raise
#try and except: try- the statement which may cause an exception
#except- the block of code that handles the exception
a = 10
try:
    data = int(input("enter a number: "))
    print(a + data)
except ValueError: #if there is a ValueError
    #except NameError: if there is a NameError
    print("Invalid input. Please enter a number.")
#except: if there is any other exception or we don't know the type of exception
except:
    print("An error occurred.")