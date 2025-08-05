
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def main_menu():
    buttons = [
        [KeyboardButton(text="1️⃣ Import go‘shti")],
        [KeyboardButton(text="2️⃣ Savdo (sotilgan go‘shtlar)")],
        [KeyboardButton(text="3️⃣ Qarzdorlar ro‘yxati")],
        [KeyboardButton(text="4️⃣ PDF hisobot")]
    ]
    return ReplyKeyboardMarkup(keyboard=buttons, resize_keyboard=True)
