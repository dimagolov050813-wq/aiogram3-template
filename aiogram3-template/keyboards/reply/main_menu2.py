from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

menu = ReplyKeyboardMarkup(
    row_width=3,
    resize_keyboard=True,
    keyboard=[
        [KeyboardButton(text="bulba")],
        [KeyboardButton(text="ketchup")],
        [KeyboardButton(text="NEGR")],
        [KeyboardButton(text="/kartina")],
        [KeyboardButton(text="/inline")]
    ]
)

menu2 = ReplyKeyboardMarkup(
    row_width=3,
    resize_keyboard=True,
    keyboard=[
        [KeyboardButton(text="1")],
        [KeyboardButton(text="2")],
        [KeyboardButton(text="3")],
        [KeyboardButton(text="4")],
        [KeyboardButton(text="5")]
    ]
)