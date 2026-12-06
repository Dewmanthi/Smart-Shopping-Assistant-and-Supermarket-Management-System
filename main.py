# EC1451 - Assignment 1: Smart Shopping Assistant and Supermarket Management

# PART 1 - MEMBER 1: System setup, shared functions and main menu

def create_products():
    # Each row: [ID, name, category, price in LKR, stock quantity]
    return [
        ["P001", "Rice", "Groceries", 250.00, 4],
        ["P002", "Dhal", "Groceries", 320.00, 3],
        ["P003", "Tea", "Beverages", 450.00, 5],
        ["P004", "Milk", "Beverages", 380.00, 8],
        ["P005", "Orange Juice", "Beverages", 220.00, 12],
        ["P006", "Soap", "Household", 150.00, 18],
        ["P007", "Sugar", "Groceries", 290.00, 25],
        ["P008", "Bottled Water", "Beverages", 90.00, 30],
        ["P009", "Dishwash Liquid", "Household", 550.00, 40],
        ["P010", "Biscuits", "Groceries", 180.00, 50]
    ]


def find_by_id(rows, product_id):
    for row in rows:
        if row[0] == product_id:
            return row
    return []


def print_product(product):
    print(product[0], "|", product[1], "|", product[2],
          "|", round(product[3], 2), "|", product[4])


def print_product_header():
    print("ID | Name | Category | Price (LKR) | Stock")
    print("-" * 65)


def view_products(products):
    print_product_header()
    for product in products:
        print_product(product)


def read_nonempty(prompt):
    while True:
        value = input(prompt).strip()
        if value != "":
            return value
        print("Input cannot be empty.")


def valid_digits(value):
    # Accept only ordinary digits; limit length before number conversion.
    if value == "" or len(value) > 9:
        return False
    for character in value:
        if character not in "0123456789":
            return False
    return True


def read_whole_number(prompt, minimum):
    while True:
        value = input(prompt).strip()
        if valid_digits(value):
            number = int(value)
            if number >= minimum:
                return number
        print("Enter a whole number from", minimum, "to 999999999.")


def read_price(prompt):
    # A price may have up to two decimal places, e.g. 120 or 120.50.
    while True:
        value = input(prompt).strip()
        parts = value.split(".")
        valid = False
        if len(parts) == 1:
            valid = valid_digits(parts[0])
        elif len(parts) == 2:
            if valid_digits(parts[0]) and valid_digits(parts[1]):
                if len(parts[1]) <= 2:
                    valid = True
        if valid:
            price = float(value)
            if price > 0:
                return price
        print("Enter a positive price with up to two decimal places.")


def main():
    products = create_products()
    # sales[0] = completed purchase count; sales[1] = total revenue.
    sales = [0, 0.00]

    while True:
        print("\n=== SMART SHOPPING ASSISTANT ===")
        print("1. Customer Portal")
        print("2. Officer Portal")
        print("3. Exit")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            customer_portal(products, sales)
        elif choice == "2":
            officer_portal(products, sales)
        elif choice == "3":
            print("Thank you. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


# PART 2 - MEMBER 2: Customer portal, cart, billing and checkout

def search_product(products):
    product_id = input("Enter product ID: ").strip().upper()
    product = find_by_id(products, product_id)
    if product == []:
        print("Product not found.")
    else:
        print_product_header()
        print_product(product)


def add_to_cart(products, cart):
    product_id = input("Enter product ID: ").strip().upper()
    product = find_by_id(products, product_id)
    if product == []:
        print("Product not found.")
        return

    # Check stock including quantities already in the cart.
    cart_item = find_by_id(cart, product_id)
    already_added = 0
    if cart_item != []:
        already_added = cart_item[1]
    available = product[4] - already_added
    if available <= 0:
        print("No more stock available for this product.")
        return

    quantity = read_whole_number("Enter quantity: ", 1)
    if quantity > available:
        print("Insufficient stock. You can add only", available, "more unit(s).")
        return

    if cart_item == []:
        cart.append([product_id, quantity])
    else:
        cart_item[1] = cart_item[1] + quantity
    print("Added to cart. Stock has not changed yet.")


def calculate_bill(products, cart):
    total = 0.00
    for item in cart:
        product = find_by_id(products, item[0])
        line_total = round(product[3] * item[1], 2)
        total = total + line_total
    return round(total, 2)


def show_cart(products, cart):
    if len(cart) == 0:
        print("Your cart is empty.")
        return
    print("ID | Name | Qty | Price (LKR) | Amount (LKR)")
    print("-" * 60)
    for item in cart:
        product = find_by_id(products, item[0])
        line_total = round(product[3] * item[1], 2)
        print(item[0], "|", product[1], "|", item[1],
              "|", round(product[3], 2), "|", line_total)
    print("Total bill: LKR", calculate_bill(products, cart))


def checkout(products, cart, sales):
    if len(cart) == 0:
        print("Your cart is empty. Add products first.")
        return

    # Recheck every item before changing ANY stock.
    for item in cart:
        product = find_by_id(products, item[0])
        if product == [] or item[1] > product[4]:
            print("Stock check failed. Purchase not completed.")
            return

    show_cart(products, cart)
    while True:
        answer = input("Confirm purchase? (Y/N): ").strip().upper()
        if answer == "Y" or answer == "N":
            break
        print("Please enter Y or N.")

    if answer == "N":
        cart.clear()
        print("Purchase cancelled. Stock and sales are unchanged.")
        return

    # The customer has confirmed: now update stock and sales.
    total = calculate_bill(products, cart)
    for item in cart:
        product = find_by_id(products, item[0])
        product[4] = product[4] - item[1]
    sales[0] = sales[0] + 1
    sales[1] = round(sales[1] + total, 2)

    print("\n========== PURCHASE RECEIPT ==========")
    print("Purchase number:", sales[0])
    show_cart(products, cart)
    print("Purchase successful. Thank you!")
    print("======================================")
    cart.clear()


def customer_portal(products, sales):
    # A fresh cart for each customer session.
    cart = []
    while True:
        print("\n=== CUSTOMER PORTAL ===")
        print("1. View products")
        print("2. Search product by ID")
        print("3. Add product to cart")
        print("4. View cart and bill")
        print("5. Checkout (confirm or cancel)")
        print("6. Return to main menu (discard cart)")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            view_products(products)
        elif choice == "2":
            search_product(products)
        elif choice == "3":
            add_to_cart(products, cart)
        elif choice == "4":
            show_cart(products, cart)
        elif choice == "5":
            checkout(products, cart, sales)
        elif choice == "6":
            if len(cart) > 0:
                print("Unpurchased cart discarded. Stock and sales unchanged.")
            break
        else:
            print("Invalid choice. Try again.")


# PART 3 - MEMBER 3: Officer portal, stock management and sales report

def officer_login():
    username = input("Username: ").strip()
    password = input("Password: ")
    if username == "officer" and password == "admin123":
        print("Login successful.")
        return True
    print("Invalid username or password.")
    return False


def add_product(products):
    product_id = read_nonempty("New product ID: ").upper()
    if find_by_id(products, product_id) != []:
        print("Product ID already exists.")
        return
    name = read_nonempty("Product name: ")
    category = read_nonempty("Category: ")
    price = read_price("Price (LKR): ")
    stock = read_whole_number("Stock quantity: ", 0)
    products.append([product_id, name, category, price, stock])
    print("New product added successfully.")


def update_product(products):
    product_id = input("Enter product ID: ").strip().upper()
    product = find_by_id(products, product_id)
    if product == []:
        print("Product not found.")
        return
    print("1. Update price")
    print("2. Update stock quantity")
    choice = input("Enter choice: ").strip()
    if choice == "1":
        product[3] = read_price("New price (LKR): ")
        print("Price updated successfully.")
    elif choice == "2":
        product[4] = read_whole_number("New stock quantity: ", 0)
        print("Stock updated successfully.")
    else:
        print("Invalid choice. No changes made.")


def view_low_stock(products):
    print("\nLow-stock products (5 units or fewer):")
    print_product_header()
    found = False
    for product in products:
        if product[4] <= 5:
            print_product(product)
            found = True
    if not found:
        print("No low-stock products.")


def show_sales_report(sales):
    print("\n=== SALES REPORT ===")
    print("Completed purchases:", sales[0])
    print("Total revenue: LKR", round(sales[1], 2))


def officer_portal(products, sales):
    if not officer_login():
        return
    while True:
        print("\n=== OFFICER PORTAL ===")
        print("1. View all products")
        print("2. Add new product")
        print("3. Update product price or stock")
        print("4. View low-stock products")
        print("5. View sales report")
        print("6. Logout")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            view_products(products)
        elif choice == "2":
            add_product(products)
        elif choice == "3":
            update_product(products)
        elif choice == "4":
            view_low_stock(products)
        elif choice == "5":
            show_sales_report(sales)
        elif choice == "6":
            print("Logged out.")
            break
        else:
            print("Invalid choice. Try again.")

main()
