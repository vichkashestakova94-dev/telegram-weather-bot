"""Handle city selection and return current weather."""

import asyncio
import logging

import aiohttp
from aiogram import Router
from aiogram.types import Message

from bot.config import CITIES
from bot.services.weather import fetch_weather, format_weather_message

router = Router(name="weather")
logger = logging.getLogger(__name__)

# User-friendly error messages (no technical details)
ERR_NETWORK = "Не удалось получить погоду. Проверьте интернет и попробуйте позже."
ERR_SERVICE = "Сервис погоды временно недоступен. Попробуйте позже."


@router.message(lambda m: m.text and m.text.strip() in CITIES)
async def on_city_selected(message: Message) -> None:
    """User pressed a city button: fetch weather and reply."""
    city_name = message.text.strip()
    lat, lon = CITIES[city_name]
    await message.bot.send_chat_action(message.chat.id, "typing")
    try:
        weather = await fetch_weather(lat, lon)
        text = format_weather_message(city_name, weather)
        await message.answer(text)
    except (asyncio.TimeoutError, aiohttp.ServerTimeoutError, aiohttp.ClientError, ConnectionError):
        logger.warning("Weather API timeout or network error for city=%s", city_name)
        await message.answer(ERR_NETWORK)
    except aiohttp.ClientResponseError as e:
        logger.warning("Weather API HTTP error for city=%s: %s %s", city_name, e.status, e.message)
        await message.answer(ERR_SERVICE)
    except Exception as e:
        logger.exception("Weather fetch failed for city=%s: %s", city_name, e)
        await message.answer(ERR_SERVICE)
