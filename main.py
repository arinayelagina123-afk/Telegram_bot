from aiogram import Bot, Dispatcher, Router
from config import TELEGRAM_BOT_TOKEN
from aiogram.types import Message
from aiogram.filters import Command
import asyncio
import logging
from handlers import router
from states.states import RegistrationProfile


bot = Bot(token=TELEGRAM_BOT_TOKEN)
dp = Dispatcher()
dp.include_router(router)

logging.basicConfig(level=logging.INFO
                    , format='%(asctime)s - %(levelname)s - %(message)s')


async def main():
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())
