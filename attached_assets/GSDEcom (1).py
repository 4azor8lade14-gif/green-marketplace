# Define a class to represent a Product
class Product:
    def __init__(self, id, name, price):
        # Initialize product with given id, name, and price
        pass


# Define a class for ShoppingCart
class ShoppingCart:
    def __init__(self):
        # Initialize an empty list to store products in the cart
        pass

    def add_product(self, product):
        # Add the given product to the cart
        pass

    def remove_product(self, product):
        # Remove the given product from the cart if it exists
        pass

    def calculate_total(self):
        # Calculate and return the total price of all products in the cart
        pass

    def display_cart(self):
        # Print the details of all products in the cart
        # If the cart is empty, print "Your cart is empty."
        pass


# Define a class for Customer
class Customer:
    def __init__(self, name, email):
        # Initialize customer with name and email
        # Create an empty shopping cart for the customer
        pass

    def add_to_cart(self, product):
        # Add a product to the customer’s shopping cart
        pass

    def remove_from_cart(self, product):
        # Remove a product from the customer’s shopping cart
        pass

    def checkout(self):
        # Calculate total cost of items in cart
        # Display the total amount the customer needs to pay
        pass


# List of available products
# Create multiple product objects with different IDs, names, and prices
# Example: Product(1, "iPhone", 1000)
# Store them in a list
products = [
    # Add product objects here
]

# Create a customer object with a name and email
customer = None  # Initialize customer object

print("Welcome to the e-commerce store!")
print("Here are some available products:")

# Loop through the product list and display their details
# Example format: "1. iPhone - $1000"

while True:
    print("\nSelect an option from below:")
    print("1. Add a product to the cart")
    print("2. Display cart")
    print("3. Remove a product from the cart")
    print("4. Checkout")
    user_input = input("Enter option number: ")

    if user_input == '1':
        # Ask the user for a product ID
        # Find the product with the given ID in the product list
        # If found, add it to the customer's cart
        # Otherwise, print "Invalid product ID. Please try again."
        pass

    elif user_input == '2':
        # Call the method to display the contents of the cart
        pass

    elif user_input == '3':
        # Ask the user for a product ID to remove
        # Find the product in the customer's cart
        # If found, remove it from the cart
        # Otherwise, print "Invalid product ID. Please try again."
        pass

    elif user_input == '4':
        # Process checkout by displaying the total price of all items in the cart
        # Exit the loop after checkout
        pass

    else:
        print("Invalid option. Please try again.")
