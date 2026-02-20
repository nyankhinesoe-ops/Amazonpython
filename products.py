from storage import load_json, save_json

PRODUCTS_FILE = "products.json"

DEFAULT_PRODUCTS = [
    {"product_id": "P1001", "name": "USB-C Cable", "price": 9.99, "stock": 30},
    {"product_id": "P1002", "name": "Wireless Mouse", "price": 19.99, "stock": 15},
    {"product_id": "P1003", "name": "Laptop Stand", "price": 29.99, "stock": 10},
    {"product_id": "P1004", "name": "Mechanical Keyboard", "price": 79.99, "stock": 8}
]

class ProductCatalog:
    def __init__(self):
        self.products = load_json(PRODUCTS_FILE, DEFAULT_PRODUCTS)

    def _save(self):
        save_json(PRODUCTS_FILE, self.products)

    def list_all(self):
        return self.products

    def find_by_id(self, product_id: str):
        for p in self.products:
            if p["product_id"] == product_id:
                return p
        return None

    def search(self, keyword: str):
        k = keyword.strip().lower()
        if not k:
            return []
        return [p for p in self.products if k in p["name"].lower()]

    def update_stock(self, product_id: str, new_stock: int) -> bool:
        p = self.find_by_id(product_id)
        if not p:
            return False
        if new_stock < 0:
            return False
        p["stock"] = new_stock
        self._save()
        return True

    def deduct_stock(self, product_id: str, qty: int) -> bool:
        p = self.find_by_id(product_id)
        if not p:
            return False
        if qty <= 0:
            return False
        if p["stock"] < qty:
            return False
        p["stock"] -= qty
        self._save()
        return True
