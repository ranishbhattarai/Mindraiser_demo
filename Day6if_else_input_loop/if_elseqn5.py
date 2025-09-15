# Q4. 
# create a list of product and list of price respectively
# a = ["abn","sdj"]
# b = [20, 50]
# get 3 index from user, 
# access the product and price of the given index
# calculate the total price of the products
# Print: Product and its price, Total price
products = ["apple", "banana", "orange", "grape", "mango"]
prices = [100, 50, 80, 120, 150]

total_price = 0
for i in range(3):
    index = int(input("Enter index (0-4): "))
    if 0 <= index < len(products):
        print(f"Product: {products[index]}, Price: {prices[index]}")
        total_price += prices[index]
    else:
        print("Invalid index.")

print(f"Total price: {total_price}")