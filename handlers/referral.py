from core.referral_store import get_ref_count, get_ref_link

def register_referral(bot):
    @bot.message_handler(commands=['ref'])
    @bot.message_handler(func=lambda m: m.text == "👥 Рефералы")
    def referral_cmd(message):
        user_id = message.from_user.id

        bot_info = bot.get_me()
        link = get_ref_link(user_id, bot_info.username)
        count = get_ref_count(user_id)

        bot.send_message(
            message.chat.id,
            f"👥 *Реферальная программа*\n\n"
            f"Приглашай друзей и получай бонусы!\n\n"
            f"🔗 Твоя ссылка:\n`{link}`\n\n"
            f"👤 Приглашено друзей: *{count}*\n\n"
            f"💡 Поделись ссылкой — когда друг зарегистрируется, "
            f"ты получишь уведомление!",
            parse_mode="Markdown"
        )
