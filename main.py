from aiogram import Bot, Dispatcher, F
from config import BOT_TOKEN
from aiogram.types import Message
from aiogram.filters import Command
import asyncio
import logging

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')


@dp.message(Command('start'))
async def cmd_start(message: Message):
    await message.answer('Привет')


@dp.message(Command('help'))
async def cmd_help(message: Message):
    help_text = """
    /start - начать
    /asd - asd
    /asd - gfdfd
    """
    await message.answer(help_text)


@dp.message(F.text)
async def cmd_text(message: Message):
    await message.answer(f'->{message.text}')


async def main():
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())
