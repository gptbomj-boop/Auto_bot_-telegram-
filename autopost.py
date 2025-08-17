import telebot
import time

TOKEN = "8450398192:AAEktLQKQ3sKaZtkB53rUjPp5xJASrc7yNw"
bot = telebot.TeleBot(TOKEN)

CHANNEL_USERNAME = "@ai_fast_tips"

# Список постов
posts = [
    "🔥 Совет дня: Учись по 30 минут в день — и через год ты будешь впереди 90% людей.",
    "💡 Факт: Успешные люди читают минимум 20–30 книг в год.",
    "⚡ Мотивация: Начни сегодня, завтра будет уже легче.",
]

# Интервал между постами (в секундах). 3600 = 1 час
DELAY = 3600

for post in posts:
    bot.send_message(CHANNEL_USERNAME, post)
    print(f"Отправлено: {post}")
    time.sleep(DELAY)
