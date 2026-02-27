"""Entry point: run bot with polling."""

import logging
import sys

from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties
from aiogram.types import ErrorEvent

from bot.config import Config
from bot.handlers import start_router, weather_router

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    stream=sys.stdout,
)
logger = logging.getLogger(__name__)


async def on_error(event: ErrorEvent) -> None:
    """Global error handler: log and avoid silent failures."""
    logger.exception("Update %s caused error: %s", event.update, event.exception)
    if event.update.message:
        try:
            await event.update.message.answer(
                "Произошла ошибка. Попробуйте ещё раз или команду /start."
            )
        except Exception:
            pass


async def main() -> None:
    config = Config.from_env()
    bot = Bot(
        token=config.bot_token,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    dp = Dispatcher()
    dp.error.register(on_error)
    dp.include_router(start_router)
    dp.include_router(weather_router)
    await dp.start_polling(bot)


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
