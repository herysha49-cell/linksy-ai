class ShortTermMemory:
    def __init__(self, max_size=10):
        self.memory = {}
        self.max_size = max_size
    
    def add(self, user_id, data):
        if user_id not in self.memory:
            self.memory[user_id] = []
        
        self.memory[user_id].append(data)
        
        if len(self.memory[user_id]) > self.max_size:
            self.memory[user_id].pop(0)
    
    def get(self, user_id):
        return self.memory.get(user_id, [])
    
    def clear(self, user_id):
        if user_id in self.memory:
            self.memory[user_id] = []