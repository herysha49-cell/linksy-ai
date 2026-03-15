from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton, LabeledPrice
from core.premium_store import is_premium, add_premium, get_expires, STARS_REQUIRED

def register_premium(bot):
    @bot.message_handler(commands=['premium'])
    @bot.message_handler(func=lambda m: m.text == "⭐ Премиум")
    def premium_cmd(message):
        user_id = message.from_user.id

        if is_premium(user_id):
            expires = get_expires(user_id)
            bot.send_message(
                message.chat.id,
                f"✅ *У тебя уже есть Премиум!*\n\n"
                f"⏳ Действует: {expires}\n\n"
                f"Все функции доступны без ограничений 🔓",
                parse_mode="Markdown"
            )
            return

        kb = InlineKeyboardMarkup()
        kb.add(InlineKeyboardButton(
            f"⭐ Купить за {STARS_REQUIRED} звёзд",
            callback_data="buy_premium"
        ))

        bot.send_message(
            message.chat.id,
            f"⭐ *Linksy AI Премиум*\n\n"
            f"За {STARS_REQUIRED} звёзд Telegram ты получаешь:\n\n"
            f"🔓 ИИ без каких-либо ограничений\n"
            f"🎨 Генерация изображений без лимита\n"
            f"⚡ Приоритетные ответы\n"
            f"👑 Особый статус\n\n"
            f"💡 Звёзды можно купить прямо в Telegram",
            parse_mode="Markdown",
            reply_markup=kb
        )

    @bot.callback_query_handler(func=lambda c: c.data == "buy_premium")
    def buy_premium_callback(call):
        bot.answer_callback_query(call.id)
        try:
            bot.send_invoice(
                chat_id=call.message.chat.id,
                title="⭐ Linksy AI Премиум",
                description=f"Премиум доступ на 30 дней — ИИ без ограничений",
                invoice_payload="premium_30days",
                provider_token="",  # пустой = оплата звёздами
                currency="XTR",     # XTR = Telegram Stars
                prices=[LabeledPrice("Премиум 30 дней", STARS_REQUIRED)]
            )
        except Exception as e:
            bot.send_message(call.message.chat.id, f"❌ Ошибка: {e}")

    @bot.pre_checkout_query_handler(func=lambda q: True)
    def pre_checkout(query):
        bot.answer_pre_checkout_query(query.id, ok=True)

    @bot.message_handler(content_types=['successful_payment'])
    def successful_payment(message):
        user_id = message.from_user.id
        payload = message.successful_payment.invoice_payload

        if payload == "premium_30days":
            add_premium(user_id, days=30)
            from handlers.start import main_menu
            bot.send_message(
                message.chat.id,
                "🎉 *Оплата прошла успешно!*\n\n"
                "✅ Премиум активирован на *30 дней*\n"
                "🔓 Все ограничения сняты!\n\n"
                "Наслаждайся Linksy AI на полную! 🚀",
                parse_mode="Markdown",
                reply_markup=main_menu(user_id)
            )
