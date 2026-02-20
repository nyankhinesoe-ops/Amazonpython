from users import UserManager
from products import ProductCatalog
from cart import CartManager
from orders import OrderManager

def read_int(prompt: str) -> int | None:
    s = input(prompt).strip()
    try:
        return int(s)
    except ValueError:
        return None

def pause():
    input("\nPress Enter to continue...")

def show_products(catalog: ProductCatalog):
    print("\nProducts")
    print("ID     Name                      Price     Stock")
    for p in catalog.list_all():
        print(f"{p['product_id']:<6} {p['name']:<25} ${p['price']:<8} {p['stock']}")

def show_product_details(catalog: ProductCatalog):
    pid = input("Enter Product ID: ").strip()
    p = catalog.find_by_id(pid)
    if not p:
        print("Product not found.")
        return
    print("\nProduct Details")
    print("ID:", p["product_id"])
    print("Name:", p["name"])
    print("Price: $", p["price"], sep="")
    print("Stock:", p["stock"])

def search_products(catalog: ProductCatalog):
    key = input("Search keyword: ").strip()
    results = catalog.search(key)
    if not results:
        print("No results.")
        return
    print("\nResults")
    print("ID     Name                      Price     Stock")
    for p in results:
        print(f"{p['product_id']:<6} {p['name']:<25} ${p['price']:<8} {p['stock']}")

def view_cart(username: str, carts: CartManager, catalog: ProductCatalog):
    cart = carts.get_cart(username)
    if not cart:
        print("\nCart is empty.")
        return

    print("\nYour Cart")
    print("ID     Name                      Qty   Unit      Subtotal")
    total = 0.0

    for pid, qty in cart.items():
        p = catalog.find_by_id(pid)
        if not p:
            continue
        unit = float(p["price"])
        qty = int(qty)
        sub = unit * qty
        total += sub
        print(f"{pid:<6} {p['name']:<25} {qty:<5} ${unit:<8.2f} ${sub:.2f}")

    print("Total: $", f"{total:.2f}", sep="")

def add_to_cart(username: str, carts: CartManager, catalog: ProductCatalog):
    pid = input("Product ID: ").strip()
    p = catalog.find_by_id(pid)
    if not p:
        print("Product not found.")
        return

    qty = read_int("Quantity: ")
    if qty is None or qty <= 0:
        print("Invalid quantity.")
        return

    ok = carts.add_item(username, pid, qty, int(p["stock"]))
    if not ok:
        print("Cannot add. Quantity exceeds stock.")
        return

    print("Added to cart.")

def remove_from_cart(username: str, carts: CartManager):
    pid = input("Product ID to remove: ").strip()
    choice = input("Type 'all' to remove item, or enter quantity to reduce: ").strip().lower()

    if choice == "all":
        ok = carts.remove_item(username, pid, None)
        print("Removed." if ok else "Item not in cart.")
        return

    try:
        qty = int(choice)
    except ValueError:
        print("Invalid choice.")
        return

    ok = carts.remove_item(username, pid, qty)
    print("Updated." if ok else "Item not in cart or invalid quantity.")

def checkout(username: str, carts: CartManager, catalog: ProductCatalog, orders: OrderManager):
    cart = carts.get_cart(username)
    if not cart:
        print("Cart is empty.")
        return

    for pid, qty in cart.items():
        p = catalog.find_by_id(pid)
        if not p:
            print("A product in your cart no longer exists:", pid)
            return
        if int(qty) > int(p["stock"]):
            print("Not enough stock for:", p["name"])
            return

    items = []
    total = 0.0

    for pid, qty in cart.items():
        p = catalog.find_by_id(pid)
        qty = int(qty)
        unit = float(p["price"])
        sub = unit * qty
        total += sub
        items.append({"product_id": pid, "qty": qty, "unit_price": unit})
        catalog.deduct_stock(pid, qty)

    order = orders.add_order(username, items, total)
    carts.clear_cart(username)

    print("\nReceipt")
    print("Order ID:", order["order_id"])
    print("User:", order["username"])
    print("Time:", order["timestamp"])
    print("Items:")
    for it in order["items"]:
        print("-", it["product_id"], "qty", it["qty"], "unit $", f"{it['unit_price']:.2f}")
    print("Total: $", f"{order['total']:.2f}", sep="")

def view_order_history(username: str, orders: OrderManager):
    hist = orders.history_for_user(username)
    if not hist:
        print("\nNo orders yet.")
        return

    print("\nOrder History")
    for o in hist:
        print("\nOrder:", o["order_id"], "Time:", o["timestamp"], "Total: $", f"{o['total']:.2f}", sep="")
        for it in o["items"]:
            print("  ", it["product_id"], "qty", it["qty"], "unit $", f"{it['unit_price']:.2f}")

def welcome_menu(users: UserManager) -> str | None:
    while True:
        print("\nWelcome Menu")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Choose: ").strip()

        if choice == "1":
            u = input("Username: ").strip()
            p = input("Password (min 6): ").strip()
            ok = users.register(u, p)
            print("Registered." if ok else "Register failed. Username taken or password too short.")
            pause()

        elif choice == "2":
            u = input("Username: ").strip()
            p = input("Password: ").strip()
            ok = users.login(u, p)
            if ok:
                print("Login success.")
                return u
            print("Login failed.")
            pause()

        elif choice == "3":
            return None
        else:
            print("Invalid choice.")

def store_menu(username: str, catalog: ProductCatalog, carts: CartManager, orders: OrderManager):
    while True:
        print("\nStore Menu")
        print("1. Browse products")
        print("2. Search products")
        print("3. View product details")
        print("4. Add to cart")
        print("5. Remove from cart")
        print("6. View cart")
        print("7. Checkout")
        print("8. View order history")
        print("9. Logout")

        choice = input("Choose: ").strip()

        if choice == "1":
            show_products(catalog)
            pause()
        elif choice == "2":
            search_products(catalog)
            pause()
        elif choice == "3":
            show_product_details(catalog)
            pause()
        elif choice == "4":
            add_to_cart(username, carts, catalog)
            pause()
        elif choice == "5":
            remove_from_cart(username, carts)
            pause()
        elif choice == "6":
            view_cart(username, carts, catalog)
            pause()
        elif choice == "7":
            checkout(username, carts, catalog, orders)
            pause()
        elif choice == "8":
            view_order_history(username, orders)
            pause()
        elif choice == "9":
            print("Logged out.")
            break
        else:
            print("Invalid choice.")

def main():
    users = UserManager()
    catalog = ProductCatalog()
    carts = CartManager()
    orders = OrderManager()

    while True:
        username = welcome_menu(users)
        if username is None:
            print("Goodbye.")
            break
        store_menu(username, catalog, carts, orders)

if __name__ == "__main__":
    main()
