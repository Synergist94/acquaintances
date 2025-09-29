from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import Command

bot_token = "8106150459:AAE2v1tOYVmcCE_-IjyZLAWgKkxrfwFiXHM"  # Замените на токен бота из BotFather

bot = Bot(token=bot_token)
dp = Dispatcher(bot)  # Инициализация с 1 аргументом (bot)

@dp.message(Command("start"))
async def start_handler(message: Message):
    await message.answer("Привет! Я ваш бот на aiogram. Введите /help для справки.")

@dp.message(Command("help"))
async def help_handler(message: Message):
    await message.answer("Этот бот демонстрирует базовые функции aiogram. Для начала работы используйте /start.")

if __name__ == "__main__":
    print(f"Бот запущен (токен: {bot_token})")
    dp.start_polling()
