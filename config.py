import os
from dotenv import load_dotenv

load_dotenv()

# ==================== НАСТРОЙКИ ====================
TOKEN = os.getenv("TELEGRAM_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID", "0"))
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not TOKEN:
    raise ValueError("❌ TELEGRAM_TOKEN не задан в .env файле!")
if not GROQ_API_KEY:
    raise ValueError("❌ GROQ_API_KEY не задан в .env файле!")

# База данных
DB_PATH = "database/conversations.db"

# AI настройки
MAX_CONTEXT_MESSAGES = 8
TOGETHER_API_KEY = "tgp_v1_hpj_O4hkvrLoRQ7b4B5Kz2Nd-jotykkF0LcqwTpN0p0"
