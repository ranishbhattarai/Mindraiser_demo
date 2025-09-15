# Q4. 
# create a list of product and list of price respectively
# a = ["abn","sdj"]
# b = [20, 50]
# get 3 index from user, 
# access the product and price of the given index
# calculate the total price of the products
# Print: Product and its price, Total price
products = ["apple", "banana", "orange", "grape", "mango"]
prices = [30, 20, 50, 40, 60]
total_price = 0

# Get 3 indices from the user
indices = []
for i in range(3):
    idx = int(input(f"Enter index {i+1} (0-4): "))
    indices.append(idx)

# Access the product and price of the given indices
print("\nSelected Products:")
for idx in indices:
    if 0 <= idx < len(products):  # check valid index
        print(f"Product: {products[idx]}, Price: {prices[idx]}")
        total_price += prices[idx]
    else:
        print(f"Invalid index {idx}! Skipped.")

# Show total only if something valid was selected
if total_price > 0:
    print(f"\nTotal Price: {total_price}")
else:
    print("\nNo valid products selected.")
