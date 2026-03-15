from telebot.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
from core.premium_store import is_premium, get_expires
from core.referral_store import register_referral, get_ref_count, get_ref_link
from core.subscription_check import is_subscribed, CHANNEL

def main_menu(user_id):
    kb = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    if is_premium(user_id):
        kb.add(
            KeyboardButton("💬 Новый диалог"),
            KeyboardButton("🎨 Генерация фото"),
            KeyboardButton("📊 Статистика"),
            KeyboardButton("👥 Рефералы"),
            KeyboardButton("❓ Помощь"),
            KeyboardButton("📝 Отзыв")
        )
    else:
        kb.add(
            KeyboardButton("💬 Новый диалог"),
            KeyboardButton("🎨 Генерация фото"),
            KeyboardButton("📊 Статистика"),
            KeyboardButton("👥 Рефералы"),
            KeyboardButton("⭐ Премиум"),
            KeyboardButton("❓ Помощь")
        )
    return kb

def sub_keyboard():
    kb = InlineKeyboardMarkup()
    kb.add(InlineKeyboardButton("📢 Подписаться", url=f"https://t.me/linksyia"))
    kb.add(InlineKeyboardButton("✅ Я подписался", callback_data="check_sub_start"))
    return kb

def register_start(bot):
    @bot.message_handler(commands=['start'])
    def start_cmd(message):
        user_id = message.from_user.id
        name = message.from_user.first_name
        args = message.text.split()

        # Обработка реферальной ссылки
        if len(args) > 1 and args[1].startswith("ref_"):
            try:
                referrer_id = int(args[1].split("_")[1])
                if register_referral(user_id, referrer_id):
                    try:
                        bot.send_message(referrer_id,
                            f"🎉 По твоей ссылке зарегистрировался новый пользователь!\n"
                            f"👥 Всего рефералов: {get_ref_count(referrer_id)}"
                        )
                    except:
                        pass
            except:
                pass

        # Проверка подписки
        if not is_subscribed(bot, user_id):
            bot.send_message(
                message.chat.id,
                f"👋 Привет, *{name}*!\n\n"
                f"⚡ Я *Linksy AI* — твой личный ИИ-помощник.\n\n"
                f"🔒 Для доступа подпишись на наш канал:\n\n"
                f"1️⃣ Нажми *«Подписаться»*\n"
                f"2️⃣ Вернись и нажми *«Я подписался»*",
                parse_mode="Markdown",
                reply_markup=sub_keyboard()
            )
            return

        # Показываем главное меню
        _show_main(bot, message.chat.id, user_id, name)

    @bot.callback_query_handler(func=lambda c: c.data == "check_sub_start")
    def check_sub_start(call):
        user_id = call.from_user.id
        name = call.from_user.first_name

        if is_subscribed(bot, user_id):
            bot.answer_callback_query(call.id, "✅ Подписка подтверждена!")
            bot.delete_message(call.message.chat.id, call.message.message_id)
            _show_main(bot, call.message.chat.id, user_id, name)
        else:
            bot.answer_callback_query(call.id, "❌ Ты ещё не подписался!", show_alert=True)

def _show_main(bot, chat_id, user_id, name):
    premium = is_premium(user_id)
    badge = "⭐ Премиум" if premium else "🆓 Бесплатный"
    bot.send_message(
        chat_id,
        f"👋 Привет, *{name}*!\n\n"
        f"⚡ Я *Linksy AI* — твой личный ИИ без цензуры.\n"
        f"Статус: {badge}\n\n"
        f"Могу помочь с чем угодно:\n"
        f"• 📚 Учёба и работа\n"
        f"• 💡 Идеи и творчество\n"
        f"• 💻 Программирование\n"
        f"• 🎨 Генерация изображений\n"
        f"• 🗣 Любые вопросы\n\n"
        f"Просто напиши что-нибудь! 👇",
        parse_mode="Markdown",
        reply_markup=main_menu(user_id)
    )

