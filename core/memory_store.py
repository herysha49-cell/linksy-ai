import json
import os
import time

class MemoryStore:
    def __init__(self, path="memory/user_data.json"):
        self.path = path
        self.data = self._load()
    
    def _load(self):
        if os.path.exists(self.path):
            try:
                with open(self.path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return {}
        return {}
    
    def _save(self):
        os.makedirs(os.path.dirname(self.path), exist_ok=True)
        with open(self.path, 'w', encoding='utf-8') as f:
            json.dump(self.data, f, indent=2, ensure_ascii=False)
    
    def get(self, user_id, key, default=None):
        return self.data.get(str(user_id), {}).get(key, default)
    
    def set(self, user_id, key, value):
        uid = str(user_id)
        if uid not in self.data:
            self.data[uid] = {}
        self.data[uid][key] = value
        self._save()
    
    def inc(self, user_id, key, amount=1):
        uid = str(user_id)
        if uid not in self.data:
            self.data[uid] = {}
        self.data[uid][key] = self.data[uid].get(key, 0) + amount
        self._save()
    
    def get_all(self):
        return self.data