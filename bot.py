import telebot
import schedule
import time
import requests
from io import BytesIO
from datetime import datetime

# === Твой токен и канал ===
TOKEN = "8450398192:AAEktLQKQ3sKaZtkB53rUjPp5xJASrc7yNw"
CHANNEL_ID = "@ai_fast_tips"

bot = telebot.TeleBot(TOKEN)

# === Список постов (можно расширять) ===
posts = [
    {
        "text": "⚡ Новый инструмент от OpenAI!\n\nТеперь ChatGPT умеет работать с изображениями и PDF прямо из чата. Это значит, что ты можешь загружать документы и получать анализ за секунды. 🔥\n\nПодробнее 👉 https://openai.com",
        "image": "https://i.ibb.co/djMYJ5K/ai-news.jpg"
    },
    {
        "text": "📊 ТОП-3 нейросети для работы в 2025 году:\n\n1️⃣ **ChatGPT-5** — универсальный ассистент для всего.\n2️⃣ **MidJourney v7** — лучший для генерации картинок.\n3️⃣ **Claude 3.5** — силён в аналитике больших текстов.\n\nТы уже пробовал какую-нибудь из них?",
        "image": "https://i.ibb.co/jzQqfzL/ai-top.jpg"
    },
    {
        "text": "🧠 Факт дня:\n\nПервая нейросеть появилась ещё в **1958 году** — её придумал Фрэнк Розенблатт и назвал *Перцептрон*. Сегодня это предок современных AI!\n\n🔗 Источник: https://en.wikipedia.org/wiki/Perceptron",
        "image": "https://i.ibb.co/TPyXfK1/ai-fact.jpg"
    }
]

# === Функция постинга ===
def send_post():
    if not posts:
        print("⚠️ Посты закончились!")
        return
    
    post = posts.pop(0)  # берём первый пост из списка
    try:
        img_data = requests.get(post["image"]).content
        bot.send_photo(CHANNEL_ID, photo=BytesIO(img_data), caption=post["text"], parse_mode="Markdown")
        print(f"✅ [{datetime.now()}] Пост отправлен")
    except Exception as e:
        print("❌ Ошибка:", e)

# === Расписание постинга ===
schedule.every().day.at("10:00").do(send_post)
schedule.every().day.at("14:00").do(send_post)
schedule.every().day.at("20:00").do(send_post)

print("🤖 Бот запущен и ждёт времени постинга...")

# === Основной цикл ===
while True:
    schedule.run_pending()
    time.sleep(30)
