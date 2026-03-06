from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command

router = Router()

TEXT = F.text.lower()


@router.message(TEXT.startswith('привет'))
async def cmd_text(message: Message):
    await message.answer(f'Привет!')


@router.message(TEXT == 'как дела' or TEXT == 'как дела?')
async def cmd_text(message: Message):
    await message.answer('Хорошо, а у тебя?')


@router.message(F.text)
async def cmd_text(message: Message):
    await message.answer(f'->{message.text}')
