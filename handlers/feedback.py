def register_feedback(bot):
    @bot.message_handler(commands=['feedback'])
    @bot.message_handler(func=lambda m: m.text == "📝 Отзыв")
    def feedback_cmd(message):
        msg = bot.reply_to(message, "📝 Напиши свой отзыв — я передам разработчику:")
        bot.register_next_step_handler(msg, process_feedback)

    def process_feedback(message):
        import os
        os.makedirs("logs", exist_ok=True)
        with open("logs/feedback.txt", "a", encoding='utf-8') as f:
            f.write(f"{message.from_user.id} (@{message.from_user.username}): {message.text}\n")
        bot.reply_to(message, "✅ Спасибо за отзыв! 🙏")
