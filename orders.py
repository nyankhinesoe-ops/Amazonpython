from datetime import datetime
from storage import load_json, save_json

ORDERS_FILE = "orders.json"

class OrderManager:
    def __init__(self):
        self.orders = load_json(ORDERS_FILE, [])

    def _save(self):
        save_json(ORDERS_FILE, self.orders)

    def _next_order_id(self) -> str:
        if not self.orders:
            return "O0001"
        last = self.orders[-1]["order_id"]
        try:
            n = int(last[1:])
        except ValueError:
            n = len(self.orders)
        return "O" + str(n + 1).zfill(4)

    def add_order(self, username: str, items: list[dict], total: float) -> dict:
        order = {
            "order_id": self._next_order_id(),
            "username": username,
            "items": items,
            "total": round(float(total), 2),
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.orders.append(order)
        self._save()
        return order

    def history_for_user(self, username: str) -> list[dict]:
        return [o for o in self.orders if o["username"] == username]
