# Define a class to represent a Product
class Product:
    def __init__(self, id, name, price):
        # Initialize product with given id, name, and price
        self.id = id
        self.name = name
        self.price = price


# Define a class for ShoppingCart
class ShoppingCart:
    def __init__(self):
        # Initialize an empty list to store products in the cart
        self.products = []

    def add_product(self, product):
        # Add the given product to the cart
        self.products.append(product)
        print(f"{product.name} added to cart.")

    def remove_product(self, product):
        # Remove the given product from the cart if it exists
        if product in self.products:
            self.products.remove(product)
            print(f"{product.name} removed from cart.")
        else:
            print(f"{product.name} is not in your cart.")

    def calculate_total(self):
        # Calculate and return the total price of all products in the cart
        return sum(product.price for product in self.products)

    def display_cart(self):
        # Print the details of all products in the cart
        # If the cart is empty, print "Your cart is empty."
        if not self.products:
            print("Your cart is empty.")
        else:
            print("\n===== Your Shopping Cart =====")
            for i, product in enumerate(self.products, 1):
                print(f"{i}. {product.name} - ${product.price}")
            print(f"\nTotal: ${self.calculate_total()}")
            print("=============================")


# Define a class for Customer
class Customer:
    def __init__(self, name, email):
        # Initialize customer with name and email
        # Create an empty shopping cart for the customer
        self.name = name
        self.email = email
        self.cart = ShoppingCart()

    def add_to_cart(self, product):
        # Add a product to the customer's shopping cart
        self.cart.add_product(product)

    def remove_from_cart(self, product):
        # Remove a product from the customer's shopping cart
        self.cart.remove_product(product)

    def checkout(self):
        # Calculate total cost of items in cart
        # Display the total amount the customer needs to pay
        total = self.cart.calculate_total()
        if total > 0:
            print(f"\nCheckout completed. Total amount paid: ${total}")
            print(f"Thank you for your purchase, {self.name}!")
            print(f"A confirmation email has been sent to {self.email}.")
            # Clear the cart after checkout
            self.cart.products = []
            return True
        else:
            print("Your cart is empty. Cannot proceed with checkout.")
            return False


# List of available products
# Create multiple product objects with different IDs, names, and prices
# Example: Product(1, "iPhone", 1000)
# Store them in a list
products = [
    Product(1, "Smartphone", 799),
    Product(2, "Laptop", 1299),
    Product(3, "Headphones", 199),
    Product(4, "Tablet", 499),
    Product(5, "Smartwatch", 249),
    Product(6, "Gaming Console", 399),
    Product(7, "Camera", 599),
    Product(8, "External Hard Drive", 129),
    Product(9, "Bluetooth Speaker", 79),
    Product(10, "Wireless Earbuds", 149)
]

def initialize_customer():
    """Function to create and return a new customer object"""
    print("\n=== Customer Registration ===")
    name = input("Enter your name: ")
    email = input("Enter your email: ")
    return Customer(name, email)

def display_products():
    """Function to display all available products"""
    print("\n=== Available Products ===")
    for product in products:
        print(f"{product.id}. {product.name} - ${product.price}")
    print("========================")

def find_product_by_id(product_id):
    """Function to find a product by its ID"""
    for product in products:
        if product.id == product_id:
            return product
    return None

# Create a customer object with a name and email
customer = None  # Initialize customer object

print("Welcome to the e-commerce store!")

# First, check if customer is registered
if customer is None:
    customer = initialize_customer()

print("\nHere are some available products:")

# Loop through the product list and display their details
display_products()

while True:
    print("\nSelect an option from below:")
    print("1. Add a product to the cart")
    print("2. Display cart")
    print("3. Remove a product from the cart")
    print("4. Checkout")
    print("5. Exit")
    user_input = input("Enter option number: ")

    if user_input == '1':
        # Ask the user for a product ID
        # Find the product with the given ID in the product list
        # If found, add it to the customer's cart
        # Otherwise, print "Invalid product ID. Please try again."
        try:
            product_id = int(input("Enter the product ID to add to cart: "))
            product = find_product_by_id(product_id)
            if product:
                customer.add_to_cart(product)
            else:
                print("Invalid product ID. Please try again.")
        except ValueError:
            print("Please enter a valid number.")

    elif user_input == '2':
        # Call the method to display the contents of the cart
        customer.cart.display_cart()

    elif user_input == '3':
        # Ask the user for a product ID to remove
        # Find the product in the customer's cart
        # If found, remove it from the cart
        # Otherwise, print "Invalid product ID. Please try again."
        if not customer.cart.products:
            print("Your cart is empty. Nothing to remove.")
        else:
            try:
                customer.cart.display_cart()
                product_id = int(input("Enter the product ID to remove from cart: "))
                product = find_product_by_id(product_id)
                if product:
                    customer.remove_from_cart(product)
                else:
                    print("Invalid product ID. Please try again.")
            except ValueError:
                print("Please enter a valid number.")

    elif user_input == '4':
        # Process checkout by displaying the total price of all items in the cart
        # Exit the loop after checkout
        checkout_success = customer.checkout()
        if checkout_success:
            print("Thank you for shopping with us!")
            print("Do you want to continue shopping?")
            continue_shopping = input("Enter 'yes' to continue or any other key to exit: ").lower()
            if continue_shopping != 'yes':
                print("Goodbye! We hope to see you again soon.")
                break

    elif user_input == '5':
        print("Thank you for visiting our store. Goodbye!")
        break

    else:
        print("Invalid option. Please try again.")
