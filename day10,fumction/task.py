# todo:
# get user ko name, lastname, age, address, email, contact
# create a function should accept argument
# the function should print out the introduction of the user
# this function be dynamic
def introduction(fname, lname, age, address, email, contact):
    print(f'''
          my name is {fname} {lname}.
          I am {age} years old.
          I live it {address}.
          My email is {email}.
          My contact number is {contact}.
          ''')

introduction("Ranish", "Bhattarai", 24, "Kathmandu,Nepal", "ranishbhattarai490@gmail.com", "9746890153")