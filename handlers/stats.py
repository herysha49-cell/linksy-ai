from core.memory_store import MemoryStore
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
import time

memory = MemoryStore()

def register_stats(bot):
    @bot.message_handler(commands=['stats'])
    @bot.message_handler(func=lambda m: m.text == "📊 Статистика")
    def stats_cmd(message):
        user_id = message.from_user.id
        name = message.from_user.first_name

        messages = memory.get(user_id, "messages", 0)
        last_active = memory.get(user_id, "last_active", 0)

        if last_active:
            last = time.strftime("%d.%m.%Y %H:%M", time.localtime(last_active))
        else:
            last = "только что"

        bot.send_message(
            message.chat.id,
            f"📊 *Статистика {name}*\n\n"
            f"💬 Сообщений отправлено: *{messages}*\n"
            f"🕐 Последняя активность: *{last}*\n"
            f"🆔 Ваш ID: `{user_id}`",
            parse_mode="Markdown"
        )

    @bot.callback_query_handler(func=lambda c: c.data == "stats")
    def cb_stats(call):
        bot.answer_callback_query(call.id)
        user_id = call.from_user.id
        messages = memory.get(user_id, "messages", 0)
        bot.send_message(
            call.message.chat.id,
            f"📊 Сообщений: *{messages}*\n🆔 ID: `{user_id}`",
            parse_mode="Markdown"
        )
