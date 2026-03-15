import time
import hashlib

def timestamp():
    return int(time.time())

def format_time(seconds):
    if seconds < 60:
        return f"{seconds}с"
    elif seconds < 3600:
        return f"{seconds//60}м {seconds%60}с"
    else:
        return f"{seconds//3600}ч {(seconds%3600)//60}м"

def hash_text(text):
    return hashlib.md5(text.encode()).hexdigest()[:8]

def split_text(text, max_len=4000):
    """Разбивает длинный текст на части для Telegram"""
    if len(text) <= max_len:
        return [text]
    
    parts = []
    while text:
        if len(text) <= max_len:
            parts.append(text)
            break
        
        # Ищем место для разрыва
        split_at = text.rfind('\n', 0, max_len)
        if split_at == -1:
            split_at = text.rfind(' ', 0, max_len)
        if split_at == -1:
            split_at = max_len
        
        parts.append(text[:split_at])
        text = text[split_at:].lstrip()
    
    return parts