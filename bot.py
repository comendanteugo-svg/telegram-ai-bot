import os
import threading
from flask import Flask
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# --- Переменные окружения ---
TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN")
HF_TOKEN = os.environ.get("HF_TOKEN")  # если используешь Hugging Face API

# --- Функции Telegram бота ---
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Бот запущен 🚀")

# --- Инициализация бота ---
app_bot = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
app_bot.add_handler(CommandHandler("start", start))

# --- Запуск polling в отдельном потоке ---
threading.Thread(target=app_bot.run_polling, daemon=True).start()

# --- Мини HTTP сервер для Render ---
app = Flask("dummy")

@app.route("/")
def home():
    return "Bot is running!"

# --- Render ожидает порт из переменной PORT ---
port = int(os.environ.get("PORT", 10000))
app.run(host="0.0.0.0", port=port)
