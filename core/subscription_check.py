CHANNEL = "@linksyia"

def is_subscribed(bot, user_id: int) -> bool:
    try:
        member = bot.get_chat_member(CHANNEL, user_id)
        return member.status in ("member", "administrator", "creator")
    except:
        return False

def check_sub_message(bot, message):
    """Отправляет сообщение с кнопкой подписки. Возвращает False если не подписан."""
    from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
    
    if is_subscribed(bot, message.from_user.id):
        return True

    kb = InlineKeyboardMarkup()
    kb.add(InlineKeyboardButton("📢 Подписаться на канал", url=f"https://t.me/linksyia"))
    kb.add(InlineKeyboardButton("✅ Я подписался", callback_data="check_sub"))

    bot.reply_to(message,
        "🔒 *Доступ закрыт!*\n\n"
        "Чтобы пользоваться *Linksy AI* — подпишись на наш канал.\n\n"
        "1️⃣ Нажми кнопку ниже и подпишись\n"
        "2️⃣ Вернись и нажми *«Я подписался»*",
        parse_mode="Markdown",
        reply_markup=kb
    )
    return False
