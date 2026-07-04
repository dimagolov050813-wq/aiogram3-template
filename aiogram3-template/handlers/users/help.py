from aiogram import Router, types
from aiogram.filters import Command

router = Router()

@router.message(Command("help"))
async def cmd_start(message: types.Message):
    await message.answer("Привэт, маи команды эта: /zakaz_kfc, /help, /rzaka")