#default_argument: This allows you to specify a default value for a function parameter,
#  making it optional.
def greet(fname="Ranish", lname="Bhattarai", age=20):
    print(f"Hello, {fname} {lname}! You are {age} years old.")

# Calling the function without an argument uses the default value
# greet("Ranish", "Bhattarai")
greet()