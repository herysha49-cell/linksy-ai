import json
import os

REF_FILE = "memory/referrals.json"

def _load():
    if os.path.exists(REF_FILE):
        try:
            with open(REF_FILE, "r") as f:
                return json.load(f)
        except:
            return {}
    return {}

def _save(data):
    os.makedirs("memory", exist_ok=True)
    with open(REF_FILE, "w") as f:
        json.dump(data, f, indent=2)

def register_referral(new_user_id: int, referrer_id: int) -> bool:
    """Регистрирует реферала. Возвращает True если это новый реферал."""
    data = _load()
    uid = str(new_user_id)
    rid = str(referrer_id)

    if uid in data:
        return False  # уже был зарегистрирован через реферала
    if uid == rid:
        return False  # нельзя реферить себя

    data[uid] = {"referrer": rid}

    # Увеличиваем счётчик рефералов у пригласившего
    refs_key = f"refs_{rid}"
    data[refs_key] = data.get(refs_key, 0) + 1

    _save(data)
    return True

def get_ref_count(user_id: int) -> int:
    data = _load()
    return data.get(f"refs_{user_id}", 0)

def get_ref_link(user_id: int, bot_username: str) -> str:
    return f"https://t.me/{bot_username}?start=ref_{user_id}"
