import time

class ContextManager:
    def __init__(self, max_messages=8):
        self.contexts = {}
        self.max_messages = max_messages

    def add(self, user_id, message, response):
        uid = str(user_id)
        if uid not in self.contexts:
            self.contexts[uid] = []

        self.contexts[uid].append({
            "user": message,
            "bot": response,
            "time": time.time()
        })

        # Ограничиваем длину контекста
        if len(self.contexts[uid]) > self.max_messages:
            self.contexts[uid].pop(0)

    def get_gemini_format(self, user_id) -> list:
        """Возвращает историю в формате OpenAI/Groq (role: user/assistant)"""
        uid = str(user_id)
        if uid not in self.contexts or not self.contexts[uid]:
            return []

        history = []
        for msg in self.contexts[uid]:
            history.append({"role": "user", "content": msg["user"]})
            history.append({"role": "assistant", "content": msg["bot"]})
        return history

    def get(self, user_id):
        """Возвращает историю в виде текста (для совместимости)"""
        uid = str(user_id)
        if uid not in self.contexts or not self.contexts[uid]:
            return ""
        result = ""
        for msg in self.contexts[uid]:
            result += f"User: {msg['user']}\nBot: {msg['bot']}\n"
        return result

    def clear(self, user_id):
        uid = str(user_id)
        if uid in self.contexts:
            self.contexts[uid] = []