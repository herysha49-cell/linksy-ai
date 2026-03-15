def register_voice(bot):
    @bot.message_handler(commands=['voice'])
    def voice_cmd(message):
        bot.reply_to(message,
            "🎤 **Голосовые сообщения**\n\n"
            "Функция в разработке.\n"
            "Скоро можно будет отправлять голосовые."
        )