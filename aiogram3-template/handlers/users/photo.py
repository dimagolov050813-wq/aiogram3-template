from aiogram import Router, types
from aiogram.filters import Command
from keyboards.reply.main_menu2 import menu
from keyboards.inline.main_menu import inline_menu

router = Router()

@router.message(Command("photo"))
async def cmd_photo(message: types.Message):
    url = 'https://ru.fishki.net/picsw/102012/09/post/mem/mem-0009.jpg'
    url2 = 'https://i01.fotocdn.net/s216/ce4ee7e5d1784637/public_pin_m/2935913507.jpg'
    await message.answer_photo(
        photo=url,
        caption='смищно'
    )
    await message.answer_photo(
        photo=url2,
        caption='мега-смищно'
    )
    await message.answer("Это не смешно")

@router.message(Command("knopki"))
async def show_inline_menu(message: types.Message):
    await message.answer("📋 Выбери действие:", reply_markup=inline_menu)


@router.message(lambda message: message.text == "NEGR")
async def cmd_negr(message: types.Message):
    await message.answer(
        "📋 Выбери действие:",
        reply_markup=inline_menu
    )

# Обработчик для команды /inline (если напишут как текст)
@router.message(lambda message: message.text == "inline")
async def cmd_inline_text(message: types.Message):
    await message.answer(
        "📋 Выбери действие в менюшке около эмодзи:",
        reply_markup=menu
    )