#kwargs: This allows you to pass a variable number of keyword arguments to a function, 
# gets the dictionary of keyword arguments.    
def person_details(**kwargs):#This function prints all keyword arguments
    for key, value in kwargs.items():
        print(f"{key}: {value}")


person_details(name="Alice", age=30, job="Developer", address="123 Main St", country="USA")
