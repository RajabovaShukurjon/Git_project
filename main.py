import asyncio
import requests
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message

TOKEN = "8488662907:AAG2UkXKufR4sb6C9RziUSQQRbHjFGWvMXQ"

dp = Dispatcher()


def get_usd_uzs():
    url = "https://v6.exchangerate-api.com/v6/b5d7d7b3ca896e30b9b4fbd2/pair/USD/UZS"
    r = requests.get(url, timeout=10)
    data = r.json()
    return data["conversion_rate"]


@dp.message(Command("start"))
async def start_handler(message: Message):
    await message.answer("Salom! Botga xush kelibsiz 😊")


@dp.message(Command("dollar"))
async def dollar(message: Message):
    try:
        kurs = get_usd_uzs()
        await message.answer(f"💵 1 USD = {kurs} UZS")
    except Exception:
        await message.answer("Kursni olishda xatolik yuz berdi.")


async def main():
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
