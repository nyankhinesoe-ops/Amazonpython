from storage import load_json, save_json

CARTS_FILE = "carts.json"

class CartManager:
    def __init__(self):
        self.carts = load_json(CARTS_FILE, {})

    def _save(self):
        save_json(CARTS_FILE, self.carts)

    def get_cart(self, username: str) -> dict:
        return self.carts.get(username, {})

    def set_cart(self, username: str, cart: dict) -> None:
        self.carts[username] = cart
        self._save()

    def clear_cart(self, username: str) -> None:
        self.carts[username] = {}
        self._save()

    def add_item(self, username: str, product_id: str, qty: int, available_stock: int) -> bool:
        if qty <= 0:
            return False

        cart = self.get_cart(username)
        current_qty = int(cart.get(product_id, 0))
        new_qty = current_qty + qty

        if new_qty > available_stock:
            return False

        cart[product_id] = new_qty
        self.set_cart(username, cart)
        return True

    def remove_item(self, username: str, product_id: str, qty: int | None) -> bool:
        cart = self.get_cart(username)
        if product_id not in cart:
            return False

        if qty is None:
            del cart[product_id]
            self.set_cart(username, cart)
            return True

        if qty <= 0:
            return False

        new_qty = cart[product_id] - qty
        if new_qty > 0:
            cart[product_id] = new_qty
        else:
            del cart[product_id]

        self.set_cart(username, cart)
        return True

    def cart_total(self, username: str, catalog) -> float:
        cart = self.get_cart(username)
        total = 0.0
        for pid, qty in cart.items():
            p = catalog.find_by_id(pid)
            if p:
                total += float(p["price"]) * int(qty)
        return total
