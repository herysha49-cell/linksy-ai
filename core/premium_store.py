import json
import os
import time

PREMIUM_FILE = "memory/premium.json"
ADMIN_IDS = {7716571196}  # бесплатный премиум
STARS_REQUIRED = 100

def _load():
    if os.path.exists(PREMIUM_FILE):
        try:
            with open(PREMIUM_FILE, "r") as f:
                return json.load(f)
        except:
            return {}
    return {}

def _save(data):
    os.makedirs("memory", exist_ok=True)
    with open(PREMIUM_FILE, "w") as f:
        json.dump(data, f, indent=2)

def is_premium(user_id: int) -> bool:
    if user_id in ADMIN_IDS:
        return True
    data = _load()
    uid = str(user_id)
    if uid not in data:
        return False
    expires = data[uid].get("expires", 0)
    return expires == -1 or time.time() < expires

def add_premium(user_id: int, days: int = 30):
    data = _load()
    uid = str(user_id)
    expires = time.time() + days * 86400
    data[uid] = {"expires": expires, "added": time.time()}
    _save(data)

def get_expires(user_id: int) -> str:
    if user_id in ADMIN_IDS:
        return "♾ Навсегда (админ)"
    data = _load()
    uid = str(user_id)
    if uid not in data:
        return None
    expires = data[uid].get("expires", 0)
    if expires == -1:
        return "♾ Навсегда"
    left = expires - time.time()
    if left <= 0:
        return None
    days = int(left // 86400)
    return f"{days} дн."
