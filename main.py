
import asyncio
import os
from datetime import datetime

from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import (
    Message,
    ReplyKeyboardMarkup,
    KeyboardButton
)
from dotenv import load_dotenv


# Загружаем переменные из .env
load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise ValueError("BOT_TOKEN не найден! Проверь файл .env")


# Создаём бота и диспетчер
bot = Bot(token=TOKEN)
dp = Dispatcher()


# Клавиатура
keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="👋 Привет"),
            KeyboardButton(text="ℹ️ О боте")
        ],
        [
            KeyboardButton(text="🕒 Время"),
            KeyboardButton(text="🆘 Помощь")
        ]
    ],
    resize_keyboard=True
)


# Команда /start
@dp.message(Command("start"))
async def start(message: Message):
    await message.answer(
        f"Привет, {message.from_user.first_name}! 👋\n\n"
        "Добро пожаловать в моего бота!\n"
        "Выбери нужную команду ниже 👇",
        reply_markup=keyboard
    )


# Команда /help
@dp.message(Command("help"))
async def help_command(message: Message):
    await message.answer(
        "📋 Список команд:\n\n"
        "/start — Запустить бота\n"
        "/help — Помощь\n"
        "/about — О боте\n"
        "/time — Текущее время"
    )


# Команда /about
@dp.message(Command("about"))
async def about(message: Message):
    await message.answer(
        "🤖 Я Telegram-бот!\n\n"
        "Создан на Python с использованием aiogram 3."
    )


# Команда /time
@dp.message(Command("time"))
async def time_command(message: Message):
    now = datetime.now().strftime("%H:%M:%S")
    await message.answer(f"🕒 Текущее время: {now}")


# Кнопка Привет
@dp.message(F.text == "👋 Привет")
async def hello_button(message: Message):
    await message.answer(
        f"Привет, {message.from_user.first_name}! 😊"
    )


# Кнопка О боте
@dp.message(F.text == "ℹ️ О боте")
async def about_button(message: Message):
    await message.answer(
        "Я простой Telegram-бот на Python + aiogram 3! 🤖"
    )


# Кнопка Время
@dp.message(F.text == "🕒 Время")
async def time_button(message: Message):
    now = datetime.now().strftime("%H:%M:%S")
    await message.answer(f"🕒 Сейчас: {now}")


# Кнопка Помощь
@dp.message(F.text == "🆘 Помощь")
async def help_button(message: Message):
    await help_command(message)


# Неизвестные сообщения
@dp.message()
async def unknown_message(message: Message):
    await message.answer(
        "❓ Я не понял сообщение.\n"
        "Используй /help для просмотра команд."
    )


# Запуск бота
async def main():
    print("🤖 Бот успешно запущен!")

    await bot.delete_webhook(drop_pending_updates=True)

    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())
