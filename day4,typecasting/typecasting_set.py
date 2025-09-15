# set-set()
a=("a","b",2,5,7,"6")
print(type(a))  # Output: <class 'tuple'>
b=set(a)  # Convert tuple to set
print(type(b))  # Output: <class 'set'>
print(b)  # Output: {'a', 2, 5, 7, 'b', '6'}