import telebot
from config import TOKEN
from handlers import register_all
import time

bot = telebot.TeleBot(TOKEN)
register_all(bot)

print("✅ Linksy AI")
print("⏳ Ожидание сообщений...")

while True:
    try:
        bot.polling(none_stop=True)
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        time.sleep(5)