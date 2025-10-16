import os
import threading
from flask import Flask
from telegram import Bot, Update
from telegram.ext import Updater, CommandHandler, CallbackContext

# --- Переменные окружения ---
TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN")
HF_TOKEN = os.environ.get("HF_TOKEN")  # если используешь Hugging Face API

# --- Функции Telegram бота ---
def start(update: Update, context: CallbackContext):
    update.message.reply_text("Бот запущен 🚀")

# --- Инициализация бота ---
updater = Updater(token=TELEGRAM_TOKEN, use_context=True)
dispatcher = updater.dispatcher
dispatcher.add_handler(CommandHandler("start", start))

# --- Запуск polling в отдельном потоке ---
threading.Thread(target=updater.start_polling, daemon=True).start()

# --- Мини HTTP сервер для Render ---
app = Flask("dummy")

@app.route("/")
def home():
    return "Bot is running!"

# --- Render ожидает порт из переменной PORT ---
port = int(os.environ.get("PORT", 10000))
app.run(host="0.0.0.0", port=port)
