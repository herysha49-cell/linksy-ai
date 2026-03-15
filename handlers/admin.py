from config import ADMIN_ID
from core.memory_store import MemoryStore
from core.context_manager import ContextManager
from core.premium_store import add_premium, is_premium
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
import os

memory = MemoryStore()
context_manager = ContextManager()

def register_admin(bot):
    @bot.message_handler(commands=['clear'])
    @bot.message_handler(func=lambda m: m.text == "💬 Новый диалог")
    def clear_context_cmd(message):
        user_id = message.from_user.id
        context_manager.clear(user_id)
        bot.reply_to(message, "🧹 Память очищена! Начинаем с чистого листа 🚀")

    @bot.callback_query_handler(func=lambda c: c.data == "clear")
    def cb_clear(call):
        bot.answer_callback_query(call.id, "✅ Диалог очищен!")
        context_manager.clear(call.from_user.id)
        bot.send_message(call.message.chat.id, "🧹 Память очищена! 🚀")

    @bot.message_handler(commands=['admin'])
    def admin_cmd(message):
        if message.from_user.id != ADMIN_ID:
            bot.reply_to(message, "⛔ Нет доступа")
            return

        users = len(memory.get_all())
        kb = InlineKeyboardMarkup(row_width=2)
        kb.add(
            InlineKeyboardButton("📋 Логи", callback_data="admin_logs"),
            InlineKeyboardButton("👥 Пользователи", callback_data="admin_users"),
            InlineKeyboardButton("🗑 Очистить всё", callback_data="admin_clearall"),
        )
        bot.send_message(
            message.chat.id,
            f"👑 *Панель администратора*\n\n"
            f"👥 Всего пользователей: *{users}*\n\n"
            f"Выдать премиум: `/givepremium <user_id> <дней>`",
            parse_mode="Markdown",
            reply_markup=kb
        )

    @bot.message_handler(commands=['givepremium'])
    def give_premium_cmd(message):
        if message.from_user.id != ADMIN_ID:
            return
        parts = message.text.split()
        if len(parts) < 3:
            bot.reply_to(message, "❌ Использование: /givepremium <user_id> <дней>")
            return
        try:
            uid = int(parts[1])
            days = int(parts[2])
            add_premium(uid, days)
            bot.reply_to(message, f"✅ Выдан премиум пользователю {uid} на {days} дней")
            try:
                bot.send_message(uid, f"🎉 Тебе выдан *Премиум* на *{days} дней*!\n🔓 Все функции разблокированы!", parse_mode="Markdown")
            except:
                pass
        except Exception as e:
            bot.reply_to(message, f"❌ Ошибка: {e}")

    @bot.callback_query_handler(func=lambda c: c.data.startswith("admin_"))
    def admin_callbacks(call):
        if call.from_user.id != ADMIN_ID:
            bot.answer_callback_query(call.id, "⛔ Нет доступа")
            return

        if call.data == "admin_logs":
            bot.answer_callback_query(call.id)
            try:
                if os.path.exists("logs/bot.log"):
                    with open("logs/bot.log", "r", encoding='utf-8') as f:
                        logs = f.read()[-1500:]
                    bot.send_message(call.message.chat.id, f"📋 Логи:\n\n{logs}")
                else:
                    bot.send_message(call.message.chat.id, "❌ Логи пусты")
            except Exception as e:
                bot.send_message(call.message.chat.id, f"❌ Ошибка: {e}")

        elif call.data == "admin_users":
            bot.answer_callback_query(call.id)
            count = len(memory.get_all())
            bot.send_message(call.message.chat.id, f"👥 Всего пользователей: *{count}*", parse_mode="Markdown")

        elif call.data == "admin_clearall":
            bot.answer_callback_query(call.id, "🗑 Очищено!")
            try:
                path = "memory/user_data.json"
                if os.path.exists(path):
                    os.remove(path)
                bot.send_message(call.message.chat.id, "✅ Вся память очищена")
            except Exception as e:
                bot.send_message(call.message.chat.id, f"❌ Ошибка: {e}")
