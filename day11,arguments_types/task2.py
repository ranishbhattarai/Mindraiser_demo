# todo: Ecommerce
# create dictionary  containing user details like username, password, usertype(buyer/seller)
# create dictionary containing product details(name, description, price)
# get user detail username, password, check if it is a valid user
# if user is valid: Login success and get the usertype
# check the usertype: if it is buyer: choice -> 1. Get Product
# if the usertype is seller: choice -> 1. Add Product(name, description, price) 2. Get my product

users={"ranish": {
    "password": "ranish123",
    "usertype": "buyer"
},
"ram": {
    "password": "ram123",
    "usertype": "seller"
}
}
products={"product1": {
    "name": "Laptop",
    "description": "Best for coding",
    "price": 1000
},
"product2": {
    "name": "Smartphone",
    "description": "Best for gaming",
    "price": 800
},
"product3": {
    "name": "Tablet",
    "description": "Best for reading",
    "price": 600
}
}


def login(username, password):
    if username in users and users[username]["password"] == password:
        print("Login successful")
        return users[username]["usertype"]
    else:
        print("Invalid username or password")

def get_product():
    for i in products:
        print(f"Name: {products[i]['name']}, Description: {products[i]['description']}, Price: {products[i]['price']}")

def add_product(name, description, price):
    new_product={
        "name": name,
        "description": description,
        "price": price
    }
    products[f"product{len(products) + 1}"] = new_product
    print(f"Name: {new_product['name']}, Description: {new_product['description']}, Price: {new_product['price']}")

input_1 = input("Enter your username: ")
input_2 = input("Enter your password: ")
user_type = login(input_1, input_2)

if user_type:
    while True:
        if user_type == "buyer":
            print("1. Get Products")
            print("2. Exit")
            choice = input("Enter your choice: ")
            if choice == "1":
                get_product()
            elif choice == "2":
                print("Exiting...")
                break
            else:
                print("Invalid choice")

        elif user_type == "seller":
            print("1. Add Product")
            print("2. Get My Products")
            print("3. Exit")
            choice = input("Enter your choice: ")
            if choice == "1":
                name = input("Enter product name: ")
                description = input("Enter product description: ")
                try:
                    price = float(input("Enter product price: "))
                    add_product(name, description, price)
                except ValueError:
                    print("Invalid price. Please enter a number.")
            elif choice == "2":
                get_product()
            elif choice == "3":
                print("Exiting...")
                break
            else:
                print("Invalid choice")