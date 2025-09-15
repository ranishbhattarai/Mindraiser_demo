#Dictionary-dict()
a=[("name", "mindraiser"), ("address", "Putali Sadak"), ("location", "Nepal")]
print(type(a))  # Output: <class 'list'>
b=dict(a)  # Convert list of tuples to dictionary
print(type(b))  # Output: <class 'dict'>
print(b)  # Output: {'name': 'mindraiser', 'address': 'Putali Sadak', 'location': 'Nepal'}
