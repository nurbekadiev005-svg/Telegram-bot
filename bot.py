import os
import asyncio
from aiohttp import web
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton
from aiogram.enums import ParseMode

API_TOKEN = "9285657053:AAFAVZYR1lqe8AZDjBbedjYbpeWc0"

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

def get_main_menu():
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Үй-бүлө")],
            [KeyboardButton(text="Ислам тарыхы")],
            [KeyboardButton(text="Мазлум-Болмо")],
            [KeyboardButton(text="Пайгамбарлар тарыхы")]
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
    "Мазлум-Болмо": {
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
    await message.answer("Саламатсызбы! Лекцияны тандаңыз:", reply_markup=get_main_menu())

@dp.message()
async def send_lecture(message: types.Message):
    category = message.text
    if category in LECTURES:
        data = LECTURES[category]
        keyboard = InlineKeyboardMarkup(
            inline_keyboard=[
                [InlineKeyboardButton(text="🎥 Видео", url=data["Видео"])],
                [InlineKeyboardButton(text="🎧 Аудио", url=data["Аудио"])]
            ]
        )
        await message.answer(f"<b>{category}</b> боюнча тандаңыз:", reply_markup=keyboard, parse_mode=ParseMode.HTML)
    else:
        await message.answer("Сураныч, менюдагы баскычтарды колдонуңуз.")

async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

async def web_server():
    app = web.Application()
    app.router.add_get('/', lambda request: web.Response(text="Bot is running"))
    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, '0.0.0.0', int(os.environ.get('PORT', 8080)))
    await site.start()

if __name__ == "__main__":
    loop = asyncio.get_event_loop()
    loop.create_task(web_server())
    loop.run_until_complete(main())
