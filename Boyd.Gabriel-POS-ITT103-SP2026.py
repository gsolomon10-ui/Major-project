# ============================================================
# Store Name: QuickMart POS System
# Course: ITT103
# ============================================================

# ----------------------
# Product Catalog (min 10 items)
# ----------------------
products = {
    "apple":       {"price": 0.50,  "stock": 100},
    "banana":      {"price": 0.30,  "stock": 150},
    "milk":        {"price": 2.50,  "stock": 40},
    "bread":       {"price": 1.75,  "stock": 30},
    "eggs":        {"price": 3.00,  "stock": 60},
    "cheese":      {"price": 4.50,  "stock": 25},
    "chicken":     {"price": 7.99,  "stock": 20},
    "rice":        {"price": 5.00,  "stock": 50},
    "juice":       {"price": 2.75,  "stock": 35},
    "water":       {"price": 1.00,  "stock": 80},
    "butter":      {"price": 3.25,  "stock": 18},
    "yogurt":      {"price": 1.50,  "stock": 45},
}

TAX_RATE        = 0.10   # 10% sales tax
DISCOUNT_THRESH = 5000   # $5000 threshold for 5% discount
DISCOUNT_RATE   = 0.05
LOW_STOCK_ALERT = 5      # alert when stock falls below 5


# ============================================================
# Helper Functions
# ============================================================

def display_menu():
    """Print the main cashier menu."""
    print("\n" + "=" * 45)
    print("        QuickMart POS System")
    print("=" * 45)
    print("  1. View Product Catalog")
    print("  2. Add Item to Cart")
    print("  3. Remove Item from Cart")
    print("  4. View Cart")
    print("  5. Checkout")
    print("  6. New Transaction")
    print("  7. Exit")
    print("=" * 45)


def display_catalog():
    """Display all products with price and stock info."""
    print("\n{:<15} {:>10} {:>10}".format("Product", "Price ($)", "Stock"))
    print("-" * 38)
    for name, info in products.items():
        stock_note = " *** LOW STOCK ***" if info["stock"] < LOW_STOCK_ALERT else ""
        print("{:<15} {:>10.2f} {:>10}{}".format(
            name.capitalize(), info["price"], info["stock"], stock_note))


def add_item(cart):
    """Add a product to the cart after validating name and quantity."""
    product_name = input("\nEnter product name: ").strip().lower()

    if product_name not in products:
        print("  [ERROR] Product '{}' not found in catalog.".format(product_name))
        return

    try:
        quantity = int(input("Enter quantity: ").strip())
        if quantity <= 0:
            print("  [ERROR] Quantity must be a positive whole number.")
            return
    except ValueError:
        print("  [ERROR] Invalid quantity. Please enter a whole number.")
        return

    available_stock = products[product_name]["stock"]
    if quantity > available_stock:
        print("  [ERROR] Insufficient stock. Only {} unit(s) available.".format(available_stock))
        return

    # Add to cart (accumulate if already there)
    if product_name in cart:
        cart[product_name] += quantity
    else:
        cart[product_name] = quantity

    # Deduct from stock
    products[product_name]["stock"] -= quantity

    # Low stock check after purchase
    remaining = products[product_name]["stock"]
    print("  [OK] {} x{} added to cart.".format(product_name.capitalize(), quantity))
    if remaining < LOW_STOCK_ALERT:
        print("  [ALERT] Low stock warning: only {} unit(s) left for {}.".format(
            remaining, product_name.capitalize()))


def remove_item(cart):
    """Remove a product from the cart and restore stock."""
    if not cart:
        print("\n  Cart is empty. Nothing to remove.")
        return

    product_name = input("\nEnter product name to remove: ").strip().lower()

    if product_name not in cart:
        print("  [ERROR] '{}' is not in the cart.".format(product_name))
        return

    # Restore stock
    products[product_name]["stock"] += cart[product_name]
    removed_qty = cart.pop(product_name)
    print("  [OK] {} (x{}) removed from cart.".format(product_name.capitalize(), removed_qty))


def view_cart(cart):
    """Display all items currently in the cart with subtotal."""
    if not cart:
        print("\n  Cart is empty.")
        return

    print("\n{:<15} {:>8} {:>10} {:>12}".format("Product", "Qty", "Unit ($)", "Total ($)"))
    print("-" * 48)
    subtotal = 0
    for name, qty in cart.items():
        price     = products[name]["price"]
        line_total = price * qty
        subtotal  += line_total
        print("{:<15} {:>8} {:>10.2f} {:>12.2f}".format(
            name.capitalize(), qty, price, line_total))
    print("-" * 48)
    print("{:<35} {:>12.2f}".format("Subtotal:", subtotal))


def calculate_totals(cart):
    """Return subtotal, discount, tax, and grand total."""
    subtotal = sum(products[n]["price"] * q for n, q in cart.items())
    discount = subtotal * DISCOUNT_RATE if subtotal > DISCOUNT_THRESH else 0
    taxable  = subtotal - discount
    tax      = taxable * TAX_RATE
    total    = taxable + tax
    return subtotal, discount, tax, total


def checkout(cart):
    """Handle payment and print receipt."""
    if not cart:
        print("\n  Cart is empty. Add items before checking out.")
        return False  # stay in same transaction

    subtotal, discount, tax, total = calculate_totals(cart)

    print("\n" + "=" * 45)
    print("            QuickMart Receipt")
    print("=" * 45)

    # Itemised list
    for name, qty in cart.items():
        price      = products[name]["price"]
        line_total = price * qty
        print("  {:<18} x{:<4} ${:.2f}".format(name.capitalize(), qty, line_total))

    print("-" * 45)
    print("  {:<30} ${:.2f}".format("Subtotal:", subtotal))
    if discount > 0:
        print("  {:<30} -${:.2f}".format("Discount (5%):", discount))
    print("  {:<30} ${:.2f}".format("Sales Tax (10%):", tax))
    print("  {:<30} ${:.2f}".format("TOTAL AMOUNT DUE:", total))
    print("-" * 45)

    # Collect payment
    while True:
        try:
            amount_paid = float(input("\n  Enter amount received from customer: $").strip())
            if amount_paid < total:
                print("  [ERROR] Insufficient payment. Amount due is ${:.2f}.".format(total))
            else:
                break
        except ValueError:
            print("  [ERROR] Please enter a valid numeric amount.")

    change = amount_paid - total
    print("\n  Amount Paid:  ${:.2f}".format(amount_paid))
    print("  Change:       ${:.2f}".format(change))
    print("\n  Thank you for shopping at QuickMart!")
    print("=" * 45)

    return True  # transaction complete


def new_transaction(cart):
    """Clear the cart for a new customer."""
    cart.clear()
    print("\n  [OK] Cart cleared. Ready for new transaction.")


# ============================================================
# Main Program Loop
# ============================================================

def main():
    cart = {}
    print("\n  Welcome to QuickMart POS System")

    while True:
        display_menu()
        choice = input("  Select option (1-7): ").strip()

        if choice == "1":
            display_catalog()

        elif choice == "2":
            add_item(cart)

        elif choice == "3":
            remove_item(cart)

        elif choice == "4":
            view_cart(cart)

        elif choice == "5":
            completed = checkout(cart)
            if completed:
                new_transaction(cart)

        elif choice == "6":
            new_transaction(cart)

        elif choice == "7":
            print("\n  Exiting QuickMart POS. Goodbye!\n")
            break

        else:
            print("\n  [ERROR] Invalid option. Please select a number between 1 and 7.")


if __name__ == "__main__":
    main()
