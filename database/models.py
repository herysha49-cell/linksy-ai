from dataclasses import dataclass
from datetime import datetime

@dataclass
class User:
    user_id: int
    username: str = None
    first_name: str = None
    last_name: str = None
    first_seen: datetime = None
    last_seen: datetime = None
    messages_count: int = 0

@dataclass
class Message:
    id: int
    user_id: int
    message: str
    response: str
    timestamp: datetime