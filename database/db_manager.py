import sqlite3
import json
from config import DB_PATH

class DatabaseManager:
    def __init__(self):
        self.conn = sqlite3.connect(DB_PATH, check_same_thread=False)
        self.cursor = self.conn.cursor()
        self._create_tables()
    
    def _create_tables(self):
        # Таблица пользователей
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                username TEXT,
                first_name TEXT,
                last_name TEXT,
                first_seen TIMESTAMP,
                last_seen TIMESTAMP,
                messages_count INTEGER DEFAULT 0
            )
        """)
        
        # Таблица сообщений
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                message TEXT,
                response TEXT,
                timestamp TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(user_id)
            )
        """)
        
        self.conn.commit()
    
    def add_user(self, user_id, username, first_name, last_name):
        self.cursor.execute("""
            INSERT OR IGNORE INTO users (user_id, username, first_name, last_name, first_seen)
            VALUES (?, ?, ?, ?, CURRENT_TIMESTAMP)
        """, (user_id, username, first_name, last_name))
        self.conn.commit()
    
    def update_user(self, user_id):
        self.cursor.execute("""
            UPDATE users SET last_seen = CURRENT_TIMESTAMP,
            messages_count = messages_count + 1
            WHERE user_id = ?
        """, (user_id,))
        self.conn.commit()
    
    def add_message(self, user_id, message, response):
        self.cursor.execute("""
            INSERT INTO messages (user_id, message, response, timestamp)
            VALUES (?, ?, ?, CURRENT_TIMESTAMP)
        """, (user_id, message, response))
        self.conn.commit()
    
    def get_user_stats(self, user_id):
        self.cursor.execute("""
            SELECT messages_count, first_seen, last_seen
            FROM users WHERE user_id = ?
        """, (user_id,))
        return self.cursor.fetchone()
    
    def close(self):
        self.conn.close()