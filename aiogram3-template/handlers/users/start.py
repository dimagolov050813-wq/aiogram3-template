from aiogram import Router, types
from aiogram.filters import Command

router = Router()

@router.message(Command("zakaz_kfc"))
async def cmd_start(message: types.Message):
    await message.answer("Ждём курьера...")