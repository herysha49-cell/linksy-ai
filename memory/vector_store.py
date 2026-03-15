# Заглушка для векторной памяти
class VectorStore:
    def __init__(self):
        self.data = {}
    
    def add(self, user_id, vector, text):
        if user_id not in self.data:
            self.data[user_id] = []
        self.data[user_id].append({"vector": vector, "text": text})
    
    def search(self, user_id, query_vector, top_k=3):
        if user_id not in self.data:
            return []
        return self.data[user_id][:top_k]