#args: This allows you to pass a variable number of arguments to a function.
def calculate_sum(*args):
    return sum(args)
print(calculate_sum(1, 2))
print(calculate_sum(1, 2, 3, 4, 5))
