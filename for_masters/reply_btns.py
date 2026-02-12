from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

markup = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Joylashuv yuborish", request_location=True)]
],resize_keyboard=True)