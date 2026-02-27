"""Keyboards for city selection."""

from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

from bot.config import CITIES


def get_cities_keyboard() -> ReplyKeyboardMarkup:
    """Build reply keyboard with Russian city names (buttons in rows of 2)."""
    names = list(CITIES.keys())
    buttons = [KeyboardButton(text=name) for name in names]
    # 2 columns
    rows = [buttons[i : i + 2] for i in range(0, len(buttons), 2)]
    return ReplyKeyboardMarkup(
        keyboard=rows,
        resize_keyboard=True,
        one_time_keyboard=False,
        input_field_placeholder="Выберите город",
    )
