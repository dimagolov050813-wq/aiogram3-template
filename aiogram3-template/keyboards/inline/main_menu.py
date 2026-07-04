from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

inline_menu = InlineKeyboardMarkup(
    row_width=1,
    inline_keyboard=[
        [InlineKeyboardButton(text="Перейти в профиль", callback_data="profile")],
        [InlineKeyboardButton(text="Уведомление", callback_data="alarm")]
    ]
)


inline_menu2 = InlineKeyboardMarkup(
    row_width=1,
    inline_keyboard=[
        [InlineKeyboardButton(text="1", callback_data="10")],
        [InlineKeyboardButton(text="2", callback_data="20")],
        [InlineKeyboardButton(text="3", callback_data="30")],
        [InlineKeyboardButton(text="4", callback_data="40")],
        [InlineKeyboardButton(text="5", callback_data="50")]
    ]
)