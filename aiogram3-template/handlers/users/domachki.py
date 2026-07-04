from aiogram import Router, types
from aiogram.filters import Command
import random

router = Router()
menu_kfc = ["Бульба", "Бургер", "Мега бульба"]

@router.message(Command("domachki"))
async def cmd_start(message: types.Message):
    await message.answer('<b>Все домашки за курс телеграмм ботов:</b> \n'
                         'Сделать 3-5 функций телеграмм бота, \n'
                         'Сделать по одной или больше клавиатур inline и reply, \n'
                         'Команда двери выводит 2 кнопри- право и лево. при нажатии на каждую какие то команды, которые приводят к разным концовкам, например: комната с сокровищами и коридор'
                         )



@router.message(lambda message: message.text == "пугалки")
async def cmd_pugalki(message: types.Message):
    await message.answer(random.randint(1, 100).__str__())


@router.message(lambda message: message.text == "kfc")
async def cmd_kfc(message: types.Message):
    await message.answer(random.choice(menu_kfc).__str__())