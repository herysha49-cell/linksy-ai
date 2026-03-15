import requests
import random
from io import BytesIO
from core.subscription_check import check_sub_message
from config import TOGETHER_API_KEY

def generate_image(prompt: str) -> BytesIO | None:
    try:
        r = requests.post(
            "https://api.together.xyz/v1/images/generations",
            headers={
                "Authorization": f"Bearer {TOGETHER_API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": "black-forest-labs/FLUX.1-schnell-Free",
                "prompt": prompt,
                "width": 1024,
                "height": 1024,
                "steps": 4,
                "n": 1,
            },
            timeout=60
        )
        data = r.json()
        if "data" in data and data["data"]:
            img_url = data["data"][0].get("url")
            if img_url:
                img = requests.get(img_url, timeout=30)
                if img.status_code == 200 and len(img.content) > 1000:
                    buf = BytesIO(img.content)
                    buf.name = "image.jpg"
                    buf.seek(0)
                    return buf
        print("Together error:", data)
    except Exception as e:
        print("Image error:", e)
    return None

def register_image(bot):
    @bot.message_handler(commands=['image'])
    def image_cmd(message):
        if not check_sub_message(bot, message):
            return

        parts = message.text.split(maxsplit=1)
        if len(parts) < 2:
            bot.reply_to(message,
                "🖼 *Генерация изображений*\n\n"
                "`/image описание картинки`\n\n"
                "Примеры:\n"
                "`/image красивый закат на море`\n"
                "`/image кот в космосе аниме`\n"
                "`/image киберпанк город ночью`",
                parse_mode="Markdown"
            )
            return

        prompt = parts[1]
        msg = bot.reply_to(message, "🎨 Генерирую...")

        image = generate_image(prompt)

        if image:
            try:
                bot.delete_message(msg.chat.id, msg.message_id)
            except:
                pass
            bot.send_photo(
                message.chat.id,
                image,
                caption=f"🎨 *{prompt}*",
                parse_mode="Markdown",
                reply_to_message_id=message.message_id
            )
        else:
            bot.edit_message_text(
                "❌ Ошибка генерации. Попробуй ещё раз.",
                msg.chat.id, msg.message_id
            )

def register_image_button(bot):
    @bot.message_handler(func=lambda m: m.text == "🎨 Генерация фото")
    def image_button(message):
        bot.reply_to(message,
            "🎨 *Генерация изображений*\n\n"
            "Напиши команду с описанием:\n"
            "`/image красивый закат на море`\n"
            "`/image кот в космосе аниме`\n"
            "`/image киберпанк город ночью`",
            parse_mode="Markdown"
        )

