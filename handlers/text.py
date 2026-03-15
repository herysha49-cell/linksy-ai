from core.ai_engine import AIEngine
from core.context_manager import ContextManager
from core.memory_store import MemoryStore
from core.subscription_check import check_sub_message
from handlers.start import main_menu
import time

ai = AIEngine()
context_manager = ContextManager()
memory = MemoryStore()

SKIP = {
    "💬 Новый диалог", "📊 Статистика", "❓ Помощь",
    "📝 Отзыв", "🎨 Генерация фото", "⭐ Премиум", "👥 Рефералы"
}

def register_text(bot):
    @bot.callback_query_handler(func=lambda c: c.data == "check_sub")
    def check_sub_callback(call):
        from core.subscription_check import is_subscribed
        if is_subscribed(bot, call.from_user.id):
            bot.answer_callback_query(call.id, "✅ Подписка подтверждена!")
            bot.delete_message(call.message.chat.id, call.message.message_id)
            bot.send_message(
                call.message.chat.id,
                "🎉 Отлично! Теперь тебе доступен *Linksy AI*!\nПиши любой вопрос 👇",
                parse_mode="Markdown",
                reply_markup=main_menu(call.from_user.id)
            )
        else:
            bot.answer_callback_query(call.id, "❌ Ты ещё не подписался!", show_alert=True)

    @bot.message_handler(func=lambda m: True)
    def text_cmd(message):
        if message.text.startswith('/') or message.text in SKIP:
            return

        # Проверка подписки
        if not check_sub_message(bot, message):
            return

        user_id = message.from_user.id
        msg = bot.reply_to(message, "⚡ Думаю...")

        try:
            history = context_manager.get_gemini_format(user_id)
            start = time.time()
            response = ai.generate(message.text, context=history)
            elapsed = time.time() - start

            context_manager.add(user_id, message.text, response)
            memory.inc(user_id, "messages")
            memory.set(user_id, "last_active", time.time())

            bot.edit_message_text(
                f"{response}\n\n⏱ {elapsed:.1f}с",
                msg.chat.id,
                msg.message_id
            )
        except Exception as e:
            bot.edit_message_text(f"❌ Ошибка: {e}", msg.chat.id, msg.message_id)
