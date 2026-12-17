import os
from aiohttp import web
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton
from aiogram.enums import ParseMode

API_TOKEN = "9285657053:AAFAVZYRllqe8AZDjBbedYqEx2weZ53E-M0"

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

def get_main_menu():
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Үй-бүлө"), KeyboardButton(text="Ислам тарыхы")],
            [KeyboardButton(text="Мазлум—Болмо"), KeyboardButton(text="Пайгамбарлар тарыхы")]
        ],
        resize_keyboard=True
    )
    return keyboard

LECTURES = {
    "Үй-бүлө": {
        "Видео": "https://youtu.be/video_link_1",
        "Аудио": "https://example.com/audio_link_1"
    },
    "Ислам тарыхы": {
        "Видео": "https://youtu.be/video_link_2",
        "Аудио": "https://example.com/audio_link_2"
    },
    "Мазлум—Болмо": {
        "Видео": "https://youtu.be/video_link_3",
        "Аудио": "https://example.com/audio_link_3"
    },
    "Пайгамбарлар тарыхы": {
        "Видео": "https://youtu.be/video_link_4",
        "Аудио": "https://example.com/audio_link_4"
    }
}

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer("Саламатсызбы! Лекция тандоо үчүн төмөнкү менюну колдонуңуз:", reply_markup=get_main_menu())

@dp.message()
async def send_lecture(message: types.Message):
    category = message.text
    if category in LECTURES:
        data = LECTURES[category]
        keyboard = InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="🎥 Видео көрүү", url=data["Видео"])],
            [InlineKeyboardButton(text="🎧 Аудио угуу", url=data["Аудио"])]
        ])
        await message.answer(f"<b>{category}</b> боюнча лекциялар:", parse_mode=ParseMode.HTML, reply_markup=keyboard)
    else:
        await message.answer("Сураныч, менюдагы баскычтарды колдонуңуз.")

async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
    async def web_server(): app = web.Application()
        
      runner = web.AppRunner(app)

await runner.setup()
site = web.TCPSite(runner, '0.0.0.0', int(os.environ.get('PORT', 8080)))
await site.start()
