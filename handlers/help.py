from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

def register_help(bot):
    @bot.message_handler(commands=['help'])
    @bot.message_handler(func=lambda m: m.text == "❓ Помощь")
    def help_cmd(message):
        kb = InlineKeyboardMarkup(row_width=2)
        kb.add(
            InlineKeyboardButton("🧹 Очистить диалог", callback_data="clear"),
            InlineKeyboardButton("📊 Статистика", callback_data="stats"),
            InlineKeyboardButton("📝 Отзыв", callback_data="feedback"),
        )
        bot.send_message(
            message.chat.id,
            "📚 *Справка Linksy AI*\n\n"
            "*Что я умею:*\n"
            "• Отвечать на любые вопросы\n"
            "• Помогать с кодом и учёбой\n"
            "• Генерировать идеи и тексты\n"
            "• 🖼 Генерировать изображения\n\n"
            "*Команды:*\n"
            "• /start — главное меню\n"
            "• /image описание — создать картинку\n"
            "• /clear — очистить память диалога\n"
            "• /stats — твоя статистика\n"
            "• /help — эта справка\n\n"
            "🧠 *Модель:* Llama 3.3 70B (Groq)\n"
            "🎨 *Изображения:* Pollinations AI\n"
            "💾 *Память:* последние 8 сообщений",
            parse_mode="Markdown",
            reply_markup=kb
        )

    @bot.callback_query_handler(func=lambda c: c.data == "feedback")
    def cb_feedback(call):
        bot.answer_callback_query(call.id)
        msg = bot.send_message(call.message.chat.id, "📝 Напиши свой отзыв:")
        bot.register_next_step_handler(msg, _process_feedback)

    def _process_feedback(message):
        with open("logs/feedback.txt", "a", encoding='utf-8') as f:
            f.write(f"{message.from_user.id}: {message.text}\n")
        bot.reply_to(message, "✅ Спасибо за отзыв!")
