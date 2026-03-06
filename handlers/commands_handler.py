from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from states.states import RegistrationProfile
from utils.utils import write_to_file

router = Router()


@router.message(Command('start'))
async def cmd_start(message: Message, state: FSMContext):
    await message.answer(f'Привет, давай зарегистрируем тебя:\nШаг 1:Какое у тебя имя?')
    await state.set_state(RegistrationProfile.waiting_name)


@router.message(RegistrationProfile.waiting_name)
async def cmd_waiting_name(message: Message, state: FSMContext):
    await message.answer('📝')
    await state.update_data(name=message.text)
    await message.answer('Шаг 2 из 3: Сколько тебе лет? Отменить /cancel ')
    await state.set_state(RegistrationProfile.waiting_years)


@router.message(RegistrationProfile.waiting_years)
async def cmd_waiting_years(message: Message, state: FSMContext):
    await message.answer('📝')
    await state.update_data(age=message.text)
    await message.answer('Шаг 3 из 3: Откуда ты? Отменить /cancel ')
    await state.set_state(RegistrationProfile.waiting_city)


@router.message(RegistrationProfile.waiting_city)
async def cmd_waiting_city(message: Message, state: FSMContext):
    await message.answer('📝')
    await state.update_data(city=message.text)
    data = await state.get_data()
    write_to_file('data/users.json', message.from_user.id, data)
    await message.answer(f'Регистрация пройдена успешно вот твои данные:{data}')
    await state.clear()


@router.message(Command('cancel'))
async def cmd_cancel(message: Message, state: FSMContext):
    await state.clear()
    await message.answer('Действие отменено.')


@router.message(Command('help'))
async def cmd_help(message: Message):
    help_text = """/start - начать
/help - помощь
/about - о нас
/whoami - о вас
    """
    await message.answer(help_text)


@router.message(Command('about'))
async def cmd_about(message: Message):
    await message.answer('Этот бот создан @Oshiies')


@router.message(Command('whoami'))
async def cmd_whoami(message: Message):
    await message.answer(f'Ваш ник: {message.from_user.first_name}\n'
                                f'Ваш айди: {message.from_user.id}' ,
                                f"ID чата: {message.chat.id}",
                                f"Тип чата: {message.chat.type}"
                         )
