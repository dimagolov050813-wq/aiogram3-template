from aiogram import Router, types
from aiogram.filters import Command
from keyboards.inline.main_menu import inline_menu2
from keyboards.reply.main_menu2 import menu2



router = Router()

@router.message(Command("rzaka"))
async def cmd_start(message: types.Message):
    await message.answer('<b> предложение жирным</b> \n'
                         '<i> наклонённый текст </i>\n'
                         '<a href="https://www.youtube.com/watch?v=c77VO3TI2WE"> а тут дур"цкая ссыль</a>'
                         '<b> я люблю булбу</b>')

@router.message(lambda message: message.text == "Желание")
async def cmd_inline_text(message: types.Message):
    await message.answer(
        "Выбери своё желание:",
        reply_markup=inline_menu2
    )

#@router.message(Command("1"))
#async def cmd_inline_text(message: types.Message):
#    await message.answer(
#        "Бесконечный запас бульбы"
#    )

@router.message(lambda message: message.text == ("2"))
async def cmd_inline_text(message: types.Message):
    await message.answer(
        "Стать зевсятиной"
    )

@router.message(lambda message: message.text == ("3"))
async def cmd_inline_text(message: types.Message):
    await message.answer(
        "Стать богом"
    )

@router.message(lambda message: message.text == ("4"))
async def cmd_inline_text(message: types.Message):
    await message.answer(
        "Всю жизнь прятаться за древом"
    )

@router.message(lambda message: message.text == ("5"))
async def cmd_inline_text(message: types.Message):
    await message.answer(
        "Заказ KFC"
    )

@router.message(lambda message: message.text == "1")
async def cmd_inline_text(message: types.Message):
    await message.answer(
        "Бесконечный запас бульбы"
    )

@router.message(lambda message: message.text == "Желание2")
async def cmd_inline_text(message: types.Message):
    await message.answer(
        "Выбери своё желание:",
        reply_markup=menu2
    )