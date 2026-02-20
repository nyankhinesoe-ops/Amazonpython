import hashlib
from storage import load_json, save_json

USERS_FILE = "users.json"

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()

class UserManager:
    def __init__(self):
        self.users = load_json(USERS_FILE, [])

    def _save(self):
        save_json(USERS_FILE, self.users)

    def username_exists(self, username: str) -> bool:
        return any(u["username"] == username for u in self.users)

    def register(self, username: str, password: str) -> bool:
        username = username.strip()
        if not username:
            return False
        if self.username_exists(username):
            return False
        if len(password) < 6:
            return False

        self.users.append({
            "username": username,
            "password": hash_password(password)
        })
        self._save()
        return True

    def login(self, username: str, password: str) -> bool:
        username = username.strip()
        pw_hash = hash_password(password)
        return any(u["username"] == username and u["password"] == pw_hash for u in self.users)
