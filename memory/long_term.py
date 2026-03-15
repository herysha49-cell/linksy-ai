import json
import os

class LongTermMemory:
    def __init__(self, path="memory/long_term.json"):
        self.path = path
        self.data = self._load()
    
    def _load(self):
        if os.path.exists(self.path):
            try:
                with open(self.path, 'r') as f:
                    return json.load(f)
            except:
                return {}
        return {}
    
    def _save(self):
        with open(self.path, 'w') as f:
            json.dump(self.data, f, indent=2)
    
    def save(self, user_id, key, value):
        if user_id not in self.data:
            self.data[user_id] = {}
        self.data[user_id][key] = value
        self._save()
    
    def load(self, user_id, key, default=None):
        return self.data.get(user_id, {}).get(key, default)