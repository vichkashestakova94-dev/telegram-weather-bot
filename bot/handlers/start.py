"""Start command and welcome message with city keyboard."""

from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

from bot.keyboards import get_cities_keyboard

router = Router(name="start")


@router.message(CommandStart())
async def cmd_start(message: Message) -> None:
    """Send welcome and show city buttons."""
    await message.answer(
        "Привет! Выберите город, чтобы узнать текущую погоду.",
        reply_markup=get_cities_keyboard(),
    )
